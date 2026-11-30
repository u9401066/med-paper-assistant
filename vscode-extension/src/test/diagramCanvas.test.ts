import { beforeEach, describe, expect, it, vi } from 'vitest';
import * as vscode from 'vscode';
import { openDiagramCanvas } from '../diagramCanvas';

vi.mock('vscode', () => ({
    workspace: { findFiles: vi.fn(), asRelativePath: vi.fn(), getWorkspaceFolder: vi.fn() },
    window: { showQuickPick: vi.fn(), showInformationMessage: vi.fn(), showErrorMessage: vi.fn() },
    extensions: { getExtension: vi.fn() },
    commands: { executeCommand: vi.fn() },
    ViewColumn: { Beside: -2 },
}));

const uri = (name: string) => ({ fsPath: name, path: name } as vscode.Uri);

describe('manuscript diagram canvas', () => {
    beforeEach(() => {
        vi.resetAllMocks();
        vi.mocked(vscode.workspace.getWorkspaceFolder).mockReturnValue({} as vscode.WorkspaceFolder);
        vi.mocked(vscode.extensions.getExtension).mockReturnValue({} as vscode.Extension<unknown>);
    });

    it('opens the diagram created in chat beside the author even with several candidates', async () => {
        const source = uri('/project/results/figures/enroll.drawio');
        vi.mocked(vscode.workspace.findFiles).mockResolvedValue([uri('/other/results/figures/study.drawio'), source]);
        await openDiagramCanvas(source.fsPath);
        expect(vscode.window.showQuickPick).not.toHaveBeenCalled();
        expect(vscode.commands.executeCommand).toHaveBeenCalledWith('vscode.openWith', source, 'hediet.vscode-drawio-text', vscode.ViewColumn.Beside);
    });

    it('reopens a saved editable PNG with the binary editor', async () => {
        const working = uri('/project/results/figures/enroll.drawio.png');
        await openDiagramCanvas(working);
        expect(vscode.commands.executeCommand).toHaveBeenCalledWith('vscode.openWith', working, 'hediet.vscode-drawio', vscode.ViewColumn.Beside);
    });

    it('rejects plain manuscript snapshots', async () => {
        await openDiagramCanvas(uri('/project/results/figures/enroll-abcdef.png'));
        expect(vscode.window.showErrorMessage).toHaveBeenCalled();
        expect(vscode.commands.executeCommand).not.toHaveBeenCalled();
    });
});
