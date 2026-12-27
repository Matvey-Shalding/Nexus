import { useDisconnectProvider } from '../hooks/useDisconnectProvider';
import { IProvider } from '../types/Provider';
import { ConnectProviderDialog } from './ConnectProviderDialog';
import { TestConnectionDialog } from './TestConnectionDialog';
import { Badge } from '@/shared/ui/badge';
import { Button } from '@/shared/ui/button';
import { useState } from 'react';

export function Provider({
	name,
	id,
	description,
	icon_path,
	user_providers,
	requires_api_key,
	requires_base_url,
	requires_model_name,
}: IProvider) {
	const {
		isConnected,
		keyHint,
		isDialogOpen,
		setIsDialogOpen,
		disconnectProvider: disconnect,
		isPending,
	} = useDisconnectProvider(user_providers, id);

	const [isOpen, setIsOpen] = useState<boolean>(false);

	return (
		<>
			<div className="border-border-subtle bg-surface rounded-xl border p-6">
				<div className="flex flex-col gap-5 sm:flex-row sm:items-center sm:justify-between">
					<div className="flex min-w-0 items-start gap-4 sm:items-center">
						<div className="border-border-subtle bg-surface-hover flex size-12 shrink-0 items-center justify-center overflow-hidden rounded-xl border">
							<img
								src={icon_path}
								alt={`${name} icon`}
								className="object-contain size-6"
							/>
						</div>

						<div className="min-w-0 space-y-1.5">
							<h3 className="text-text-primary text-base font-semibold">{name}</h3>
							<p className="text-text-muted text-sm leading-relaxed">{description}</p>
							<div className="flex flex-wrap items-center gap-2.5">
								{isConnected && keyHint && (
									<div className="pt-0.5">
										<Badge
											variant="secondary"
											className="h-6 px-2.5 py-1 text-xs font-medium"
										>
											{keyHint}
										</Badge>
									</div>
								)}
								{isConnected && (
									<>
										<Badge
											variant="success"
											className="h-6 px-2.5 py-1 text-xs font-medium"
										>
											Connected
										</Badge>
										<span className="border-border-subtle bg-canvas text-text-muted inline-flex items-center gap-1.5 rounded-md border px-2.5 py-1 text-xs font-medium">
											<span className="bg-success size-2 rounded-full" />
											Active
										</span>
									</>
								)}
							</div>
						</div>
					</div>

					<div className="flex shrink-0 items-center gap-2.5 self-end sm:self-center">
						{isConnected ? (
							<>
								<Button
									onClick={() => setIsOpen(true)}
									type="button"
									variant="outline"
								>
									Test connection
								</Button>
								<Button
									disabled={isPending}
									onClick={async () => await disconnect()}
									type="button"
									variant="secondary"
								>
									Disconnect
								</Button>
							</>
						) : (
							<Button
								type="button"
								onClick={() => setIsDialogOpen(true)}
							>
								{requires_api_key ? 'Connect API key' : 'Connect endpoint'}
							</Button>
						)}
					</div>
				</div>
			</div>
			{isConnected && (
				<TestConnectionDialog
					providerId={user_providers[0].id}
					name={name}
					iconPath={icon_path}
					isOpen={isOpen}
					setIsOpen={setIsOpen}
				/>
			)}
			<ConnectProviderDialog
				isDialogOpen={isDialogOpen}
				handleOpenChange={setIsDialogOpen}
				name={name}
				description={description}
				id={id}
				requires_api_key={requires_api_key}
				requires_base_url={requires_base_url}
				requires_model_name={requires_model_name}
			/>
		</>
	);
}
