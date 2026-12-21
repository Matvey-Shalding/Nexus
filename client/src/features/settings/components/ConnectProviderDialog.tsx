'use client';

import { useConnectProvider } from '../hooks/useConnectProvider';
import { Input } from '@/shared/components/Input';
import { Button } from '@/shared/ui/button';
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/shared/ui/dialog';

interface Props {
	isDialogOpen: boolean;
	handleOpenChange: (open: boolean) => void;
	name: string;
	description: string;
	id: number;
	requires_api_key: boolean;
	requires_base_url: boolean;
	requires_model_name: boolean;
}

export function ConnectProviderDialog({
	isDialogOpen,
	handleOpenChange,
	name,
	description,
	id,
	requires_api_key,
	requires_base_url,
	requires_model_name,
}: Props) {
	const { connectProvider, isPending, config, setConfig, reset } = useConnectProvider(handleOpenChange, id);

	return (
		<Dialog
			open={isDialogOpen}
			onOpenChange={handleOpenChange}
		>
			<DialogContent>
				<DialogHeader className="space-y-1">
					<DialogTitle>Connect {name}</DialogTitle>
					<DialogDescription>{description}</DialogDescription>
				</DialogHeader>

				<form
					onSubmit={e => {
						e.preventDefault();
						connectProvider(config);
					}}
					className="space-y-4"
				>
					{requires_api_key && (
						<Input
							required
							autoComplete="off"
							placeholder="Paste your API key"
							value={config?.api_key}
							onChange={e => setConfig(prev => ({ ...prev, api_key: e.target.value }))}
							label="API key"
							showVisibilityToggle
						/>
					)}

					{requires_base_url && (
						<Input
							type="url"
							placeholder="http://localhost:11434"
							value={config?.base_url}
							onChange={e => setConfig(prev => ({ ...prev, base_url: e.target.value }))}
							label="Base URL"
						/>
					)}

					{requires_model_name && (
						<Input
							label="Model"
							placeholder="Enter model name"
							value={config?.default_model}
							onChange={e => setConfig(prev => ({ ...prev, default_model: e.target.value }))}
						/>
					)}

					<DialogFooter className="pt-2">
						<Button
							disabled={isPending}
							type="button"
							variant="secondary"
							onClick={() => {
								reset();
								handleOpenChange(false);
							}}
						>
							Cancel
						</Button>
						<Button
							disabled={isPending}
							type="submit"
						>
							Save
						</Button>
					</DialogFooter>
				</form>
			</DialogContent>
		</Dialog>
	);
}
