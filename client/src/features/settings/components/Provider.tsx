'use client';

import { useDisconnectProvider } from '../hooks/useDisconnectProvider';
import { IProvider } from '../types/Provider';
import { ConnectProviderDialog } from './ConnectProviderDialog';
import { TestConnectionDialog } from './TestConnectionDialog';
import { cn } from '@/lib/utils';
import { Badge } from '@/shared/ui/badge';
import { Button } from '@/shared/ui/button';
import { Loader2 } from 'lucide-react';
import { AnimatePresence, motion } from 'motion/react';
import { useState } from 'react';

interface Props extends IProvider {
	defaultProviderId?: number | null;
	aiEnabled?: boolean;
}

export function Provider({
	name,
	id,
	description,
	icon_path,
	user_providers,
	requires_api_key,
	requires_base_url,
	requires_model_name,
	defaultProviderId,
	aiEnabled = true,
}: Props) {
	const {
		isConnected,
		activeConfig,
		isDialogOpen,
		setIsDialogOpen,
		disconnectProvider: disconnect,
		isPending: isDisconnecting,
	} = useDisconnectProvider(user_providers, id);

	const [isTestDialogOpen, setIsTestDialogOpen] = useState(false);

	const isDefault = Boolean(activeConfig && defaultProviderId === activeConfig.id);

	const handleDisconnect = async () => {
		setIsTestDialogOpen(false);
		try {
			await disconnect();
		} catch {
			// Handled by toast.promise in useDisconnectProvider
		}
	};

	return (
		<>
			<div
				className={cn(
					'border-border-subtle bg-surface rounded-xl border p-6 transition-colors duration-200',
					isConnected && isDefault && aiEnabled && 'border-accent/35',
				)}
			>
				<div className="flex flex-col gap-5 sm:flex-row sm:items-center sm:justify-between">
					<div className="flex min-w-0 items-start gap-4 sm:items-center">
						<div className="border-border-subtle bg-surface-hover flex size-12 shrink-0 items-center justify-center overflow-hidden rounded-xl border">
							<img
								src={icon_path}
								alt={`${name} icon`}
								className="size-6 object-contain"
							/>
						</div>

						<div className="min-w-0 space-y-1.5">
							<h3 className="text-text-primary text-base font-semibold">{name}</h3>
							<p className="text-text-muted text-sm leading-relaxed">{description}</p>

							<AnimatePresence initial={false}>
								{isConnected && activeConfig && (
									<motion.div
										initial={{ opacity: 0, height: 0 }}
										animate={{ opacity: 1, height: 'auto' }}
										exit={{ opacity: 0, height: 0 }}
										transition={{ duration: 0.16, ease: 'easeOut' }}
										className="overflow-hidden"
									>
										<div className="flex flex-wrap items-center gap-2 pt-1">
											<Badge
												variant="success"
												className="h-6 px-2.5 text-xs font-medium"
											>
												Connected
											</Badge>

											{isDefault && (
												<Badge
													variant={aiEnabled ? 'default' : 'secondary'}
													className="h-6 gap-1.5 px-2.5 text-xs font-medium"
												>
													<span
														aria-hidden="true"
														className={cn('size-1.5 rounded-full', aiEnabled ? 'bg-accent' : 'bg-text-subtle')}
													/>
													<span>{aiEnabled ? 'Default' : 'Default (paused)'}</span>
												</Badge>
											)}

											{activeConfig.key_hint && (
												<Badge
													variant="secondary"
													className="h-6 px-2.5 font-mono text-xs font-medium"
												>
													{activeConfig.key_hint}
												</Badge>
											)}

											{activeConfig.base_url && (
												<Badge
													variant="secondary"
													title={activeConfig.base_url}
													className="h-6 max-w-52 px-2.5 font-mono text-xs font-medium"
												>
													<span className="truncate">{activeConfig.base_url}</span>
												</Badge>
											)}

											{activeConfig.model && (
												<Badge
													variant="secondary"
													title={activeConfig.model}
													className="h-6 max-w-44 px-2.5 font-mono text-xs font-medium"
												>
													<span className="truncate">{activeConfig.model}</span>
												</Badge>
											)}
										</div>
									</motion.div>
								)}
							</AnimatePresence>
						</div>
					</div>

					<div className="flex shrink-0 items-center gap-2.5 self-end sm:self-center">
						{isConnected ? (
							<>
								<Button
									type="button"
									variant="outline"
									disabled={isDisconnecting}
									onClick={() => setIsTestDialogOpen(true)}
								>
									Test connection
								</Button>
								<Button
									type="button"
									variant="secondary"
									disabled={isDisconnecting}
									onClick={handleDisconnect}
								>
									{isDisconnecting ? (
										<span className="flex items-center gap-1.5">
											<Loader2 className="size-3.5 animate-spin" />
											<span>Disconnecting...</span>
										</span>
									) : (
										<span>Disconnect</span>
									)}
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

			{isConnected && activeConfig && (
				<TestConnectionDialog
					providerId={activeConfig.id}
					name={name}
					iconPath={icon_path}
					isOpen={isTestDialogOpen}
					setIsOpen={setIsTestDialogOpen}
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
