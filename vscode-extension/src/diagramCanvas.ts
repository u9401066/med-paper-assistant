import * as vscode from 'vscode';

export const openCanvasCommand = 'mdpaper.openDiagramCanvas';
const editorId = 'hediet.vscode-drawio';

export async function openDiagramCanvas(file?: vscode.Uri | string): Promise<void> {
    let uri = typeof file === 'string' ? undefined : file;
    if (!uri) {
        const files = await vscode.workspace.findFiles('**/results/figures/*.{drawio,drawio.png}');
        if (!files.length) {
            await vscode.window.showInformationMessage('Create a project diagram with @mdpaper /drawio first.');
            return;
        }
        const items = files.map(candidate => ({ label: vscode.workspace.asRelativePath(candidate), uri: candidate }));
        const fromChat = typeof file === 'string' ? items.find(item => item.uri.fsPath === file) : undefined;
        const picked = fromChat ?? (items.length === 1 ? items[0] : await vscode.window.showQuickPick(items, { placeHolder: 'Open a manuscript diagram' }));
        uri = picked?.uri;
    }
    if (!uri) { return; }
    if (!vscode.workspace.getWorkspaceFolder(uri) || !/\.drawio(?:\.png)?$/i.test(uri.path)) {
        await vscode.window.showErrorMessage('Choose a .drawio or .drawio.png file in this workspace.');
        return;
    }
    if (!vscode.extensions.getExtension(editorId)) {
        const choice = await vscode.window.showInformationMessage('Draw.io Integration opens the editable canvas in VS Code.', 'Find Draw.io Integration');
        if (choice) { await vscode.commands.executeCommand('workbench.extensions.search', '@id:' + editorId); }
        return;
    }
    const viewType = uri.path.toLowerCase().endsWith('.png') ? editorId : editorId + '-text';
    await vscode.commands.executeCommand('vscode.openWith', uri, viewType, vscode.ViewColumn.Beside);
}
