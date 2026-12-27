'use client';

import { useConnectProvider } from '../hooks/useConnectProvider';
import { ControlledInput } from '@/shared/components/ControlledInput';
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
	const { connectProvider, handleSubmit, control, isPending, reset } = useConnectProvider(
		handleOpenChange,
		id,
		requires_api_key,
		requires_base_url,
		requires_model_name,
	);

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
					onSubmit={handleSubmit(data => connectProvider(data))}
					className="space-y-4"
				>
					{requires_api_key && (
						<ControlledInput
							autoComplete="off"
							autoFocus
							fieldName="api_key"
							control={control}
							label="API key"
							placeholder="Paste your API key"
							showVisibilityToggle
						/>
					)}

					{requires_base_url && (
						<ControlledInput
							autoComplete="off"
							autoFocus={!requires_api_key}
							fieldName="base_url"
							control={control}
							label="Base URL"
							placeholder="http://localhost:11434"
							type="url"
						/>
					)}

					{requires_model_name && (
						<ControlledInput
							autoComplete="off"
							autoFocus={!requires_api_key && !requires_base_url}
							fieldName="default_model"
							control={control}
							label="Model name"
							placeholder="Enter model name"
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
