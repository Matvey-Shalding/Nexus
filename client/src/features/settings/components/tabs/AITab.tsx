'use client';

import { aiSettingsOptions, providerOptions } from '../../api/queries';
import { useUpdateSettings } from '../../hooks/useUpdateSettings';
import { Provider } from '../Provider';
import { ProviderSkeleton } from '../ProviderSkeleton';
import { SettingsTabTitle } from '../SettingsTabTitle';
import { cn } from '@/lib/utils';
import { Button } from '@/shared/ui/button';
import { Label } from '@/shared/ui/label';
import { Select, SelectContent, SelectGroup, SelectItem, SelectLabel, SelectTrigger } from '@/shared/ui/select';
import { Skeleton } from '@/shared/ui/skeleton';
import { Switch } from '@/shared/ui/switch';
import { useQuery } from '@tanstack/react-query';
import { AlertCircle, Cpu, Lock, RotateCw, Sparkles } from 'lucide-react';
import { AnimatePresence, motion } from 'motion/react';
import React from 'react';

export const AITab: React.FC = () => {
	const {
		data: providers,
		isPending: isProvidersPending,
		isError: isProvidersError,
		refetch: refetchProviders,
		isFetching: isProvidersFetching,
	} = useQuery(providerOptions());

	const {
		data: settings,
		isPending: areSettingsPending,
		isError: isSettingsError,
		refetch: refetchSettings,
		isFetching: isSettingsFetching,
	} = useQuery(aiSettingsOptions());

	const { update, isUpdating } = useUpdateSettings();

	const aiEnabled = Boolean(settings?.ai_enabled);
	const connectedProviders = providers?.filter(provider => provider.user_providers.length > 0) ?? [];
	const selectedDefaultProvider = connectedProviders.find(
		provider => provider.user_providers[0]?.id === settings?.default_user_provider_id,
	);

	const isDefaultLoading = areSettingsPending || isProvidersPending;
	const hasNoConnectedProviders = !isProvidersPending && connectedProviders.length === 0;
	const isDefaultSelectDisabled =
		isDefaultLoading || isUpdating || isSettingsError || !aiEnabled || hasNoConnectedProviders;

	const defaultProviderHint =
		!aiEnabled && !areSettingsPending
			? 'AI is currently disabled. Enable it above to use a default provider.'
			: hasNoConnectedProviders
				? 'Connect at least one provider below to choose a default.'
				: 'Used for Quick Add and AI features across Nexus.';

	const hasError = isProvidersError || isSettingsError;
	const isRefetching = isProvidersFetching || isSettingsFetching;

	const handleRetry = () => {
		if (isProvidersError) void refetchProviders();
		if (isSettingsError) void refetchSettings();
	};

	const handleDefaultProviderChange = (value: unknown) => {
		if (typeof value !== 'number' || value === settings?.default_user_provider_id) {
			return;
		}
		update({ default_user_provider_id: value });
	};

	return (
		<section className="w-full space-y-6">
			<SettingsTabTitle
				title="AI"
				subtitle="Manage AI providers and model connections."
			/>

			<AnimatePresence mode="wait">
				{hasError && (
					<motion.div
						key="ai-settings-error"
						initial={{ opacity: 0, y: -6 }}
						animate={{ opacity: 1, y: 0 }}
						exit={{ opacity: 0, y: -6 }}
						transition={{ duration: 0.15, ease: 'easeOut' }}
						role="alert"
						className="border-danger/25 bg-danger-subtle flex flex-col gap-4 rounded-xl border p-5 sm:flex-row sm:items-center sm:justify-between"
					>
						<div className="flex items-start gap-3">
							<AlertCircle className="text-danger mt-0.5 size-5 shrink-0" />
							<div className="space-y-0.5">
								<p className="text-text-primary text-sm font-medium">Couldn&apos;t load AI settings</p>
								<p className="text-text-primary/75 text-sm">Check your connection to the server and try again.</p>
							</div>
						</div>
						<Button
							type="button"
							size="sm"
							variant="secondary"
							disabled={isRefetching}
							onClick={handleRetry}
							className="self-end sm:self-center"
						>
							<RotateCw className={cn('size-3.5', isRefetching && 'animate-spin')} />
							<span>Retry</span>
						</Button>
					</motion.div>
				)}
			</AnimatePresence>

			<div className="flex flex-col gap-5">
				{/* Enable AI card */}
				<motion.div
					initial={{ opacity: 0, y: 6 }}
					animate={{ opacity: 1, y: 0 }}
					transition={{ duration: 0.18, ease: 'easeOut' }}
					className="border-border-subtle bg-surface flex items-center justify-between gap-6 rounded-xl border p-6"
				>
					<div className="flex items-start gap-4 sm:items-center">
						<div
							className={cn(
								'border-border-subtle flex size-10 shrink-0 items-center justify-center rounded-lg border transition-colors',
								aiEnabled ? 'bg-accent-subtle text-accent border-accent/25' : 'bg-surface-hover text-text-muted',
							)}
						>
							<Sparkles className="size-5" />
						</div>
						<div className="space-y-1">
							<Label
								htmlFor="ai_enabled"
								className="text-text-primary text-base font-medium"
							>
								Enable AI
							</Label>
							<p className="text-text-muted text-sm">
								Turn AI-powered features on or off across the entire application.
							</p>
						</div>
					</div>

					{areSettingsPending ? (
						<Skeleton className="h-5 w-9 shrink-0 rounded-full" />
					) : (
						<Switch
							id="ai_enabled"
							checked={aiEnabled}
							disabled={isSettingsError || isUpdating}
							onCheckedChange={checked => update({ ai_enabled: checked })}
						/>
					)}
				</motion.div>

				{/* Default provider card */}
				<motion.div
					initial={{ opacity: 0, y: 6 }}
					animate={{ opacity: 1, y: 0 }}
					transition={{ duration: 0.18, delay: 0.04, ease: 'easeOut' }}
					className={cn(
						'border-border-subtle bg-surface flex flex-col gap-4 rounded-xl border p-6 transition-opacity duration-200 sm:flex-row sm:items-center sm:justify-between',
						!isDefaultLoading && isDefaultSelectDisabled && 'opacity-65',
					)}
				>
					<div className="flex items-start gap-4 sm:items-center">
						<div className="border-border-subtle bg-surface-hover text-text-muted flex size-10 shrink-0 items-center justify-center rounded-lg border">
							<Cpu className="size-5" />
						</div>
						<div className="space-y-1">
							<span className="text-text-primary block text-base font-medium">Default provider</span>
							<p className="text-text-muted text-sm">{defaultProviderHint}</p>
						</div>
					</div>

					{isDefaultLoading ? (
						<Skeleton className="h-10 w-full shrink-0 rounded-lg sm:w-52" />
					) : (
						<Select
							value={selectedDefaultProvider?.user_providers[0]?.id ?? null}
							onValueChange={handleDefaultProviderChange}
							disabled={isDefaultSelectDisabled}
						>
							<SelectTrigger
								aria-label="Select default AI provider"
								className="bg-canvas h-10 w-full min-w-52 sm:w-52"
							>
								{selectedDefaultProvider ? (
									<span className="flex min-w-0 items-center gap-2.5">
										<img
											src={selectedDefaultProvider.icon_path}
											alt=""
											className="size-4 shrink-0 object-contain"
										/>
										<span className="text-text-primary truncate text-sm font-medium">
											{selectedDefaultProvider.name}
										</span>
									</span>
								) : (
									<span className="text-text-subtle truncate text-sm">
										{hasNoConnectedProviders ? 'No connected providers' : 'Select provider'}
									</span>
								)}
							</SelectTrigger>

							<SelectContent
								align="end"
								sideOffset={6}
								alignItemWithTrigger={false}
							>
								<SelectGroup>
									<SelectLabel>Connected providers</SelectLabel>
									{connectedProviders.map(provider => (
										<SelectItem
											key={provider.id}
											value={provider.user_providers[0].id}
											className="py-2"
										>
											<img
												src={provider.icon_path}
												alt=""
												className="size-4 shrink-0 object-contain"
											/>
											<span>{provider.name}</span>
										</SelectItem>
									))}
								</SelectGroup>
							</SelectContent>
						</Select>
					)}
				</motion.div>

				{/* Security notice */}
				{(isProvidersPending || (providers && providers.length > 0)) && (
					<div className="border-border-subtle bg-surface/60 flex items-center gap-3.5 rounded-xl border p-4">
						<div className="border-border-subtle bg-surface-hover flex size-9 shrink-0 items-center justify-center rounded-lg border">
							<Lock className="text-text-muted size-4" />
						</div>
						<p className="text-text-muted text-sm leading-relaxed">
							Your credentials are encrypted at rest and never stored in plain text. Requests route directly to your
							configured providers.
						</p>
					</div>
				)}

				{/* Providers list */}
				{isProvidersPending ? (
					<div className="flex flex-col gap-4">
						{Array.from({ length: 3 }).map((_, index) => (
							<ProviderSkeleton key={index} />
						))}
					</div>
				) : isProvidersError ? null : !providers || providers.length === 0 ? (
					<div className="border-border-subtle bg-surface text-text-muted rounded-xl border p-6 text-sm">
						No AI providers are available right now.
					</div>
				) : (
					<div className="flex flex-col gap-4">
						{providers.map((provider, index) => (
							<motion.div
								key={provider.id}
								initial={{ opacity: 0, y: 8 }}
								animate={{ opacity: 1, y: 0 }}
								transition={{ duration: 0.18, delay: index * 0.04, ease: 'easeOut' }}
							>
								<Provider
									defaultProviderId={settings?.default_user_provider_id}
									aiEnabled={aiEnabled}
									{...provider}
								/>
							</motion.div>
						))}
					</div>
				)}
			</div>
		</section>
	);
};
