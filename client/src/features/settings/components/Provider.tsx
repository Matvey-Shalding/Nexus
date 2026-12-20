'use client';

import { IProvider } from '../types/Provider';
import { cn } from '@/lib/utils';
import { Badge } from '@/shared/ui/badge';
import { Button } from '@/shared/ui/button';
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/shared/ui/dialog';
import { Input } from '@/shared/ui/input';
import { Label } from '@/shared/ui/label';
import { Cpu } from 'lucide-react';
import React, { useState } from 'react';

interface ProviderFormValues {
	api_key?: string;
	base_url?: string;
	model?: string;
}

interface ProviderProps extends IProvider {
	onSave?: (values: ProviderFormValues) => void;
}

export function Provider({
	name,
	slug,
	description,
	icon_path,
	user_providers,
	requires_api_key,
	requires_base_url,
	requires_model_name,
	onSave,
}: ProviderProps) {
	const isConnected = user_providers.length > 0;
	const activeConfig = user_providers[0];
	const keyHint = activeConfig?.key_hint;
	const isMonochromeIcon = slug === 'ollama';

	const [iconFailed, setIconFailed] = useState(false);
	const [isDialogOpen, setIsDialogOpen] = useState(false);
	const [apiKey, setApiKey] = useState('');
	const [baseUrl, setBaseUrl] = useState(activeConfig?.base_url ?? '');
	const [model, setModel] = useState(activeConfig?.model ?? '');

	const connectLabel = requires_api_key ? 'Connect API key' : 'Connect endpoint';

	const resetDraft = () => {
		setApiKey('');
		setBaseUrl(activeConfig?.base_url ?? '');
		setModel(activeConfig?.model ?? '');
	};

	const handleOpenChange = (open: boolean) => {
		setIsDialogOpen(open);
		if (!open) {
			resetDraft();
		}
	};

	const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
		event.preventDefault();
		onSave?.({
			...(requires_api_key ? { api_key: apiKey } : {}),
			...(requires_base_url ? { base_url: baseUrl } : {}),
			...(requires_model_name ? { model } : {}),
		});
	};

	const renderProviderIcon = (iconSize: string) =>
		icon_path && !iconFailed ? (
			// eslint-disable-next-line @next/next/no-img-element
			<img
				src={icon_path}
				alt={`${name} icon`}
				className={cn(iconSize, 'object-contain', isMonochromeIcon && 'dark:invert')}
				onError={() => setIconFailed(true)}
			/>
		) : (
			<Cpu className={cn(iconSize, 'text-text-muted')} />
		);

	return (
		<>
			<div className="border-border-subtle bg-surface rounded-xl border p-6">
				<div className="flex flex-col gap-5 sm:flex-row sm:items-center sm:justify-between">
					<div className="flex min-w-0 items-start gap-4 sm:items-center">
						<div className="border-border-subtle bg-surface-hover flex size-12 shrink-0 items-center justify-center overflow-hidden rounded-xl border">
							{renderProviderIcon('size-6')}
						</div>

						<div className="min-w-0 space-y-1.5">
							<div className="flex flex-wrap items-center gap-2.5">
								<h3 className="text-text-primary text-base font-semibold">{name}</h3>
								{isConnected && (
									<>
										<Badge
											variant="success"
											className="h-auto px-2.5 py-1 text-xs font-medium"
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
							<p className="text-text-muted text-sm leading-relaxed">{description}</p>
							{isConnected && keyHint && (
								<div className="pt-0.5">
									<span className="border-border-subtle bg-canvas text-text-muted inline-flex rounded-md border px-2 py-0.5 font-mono text-xs">
										{keyHint}
									</span>
								</div>
							)}
						</div>
					</div>

					<div className="flex shrink-0 items-center gap-2.5 self-end sm:self-center">
						{isConnected ? (
							<>
								<Button
									type="button"
									variant="outline"
								>
									Test connection
								</Button>
								<Button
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
								{connectLabel}
							</Button>
						)}
					</div>
				</div>
			</div>

			<Dialog
				open={isDialogOpen}
				onOpenChange={handleOpenChange}
			>
				<DialogContent>
					<DialogHeader>
						<div className="flex items-center gap-3.5">
							<div className="border-border-subtle bg-surface-hover flex size-10 shrink-0 items-center justify-center overflow-hidden rounded-lg border">
								{renderProviderIcon('size-5')}
							</div>
							<div className="min-w-0 space-y-1">
								<DialogTitle>Connect {name}</DialogTitle>
								<DialogDescription>{description}</DialogDescription>
							</div>
						</div>
					</DialogHeader>

					<form
						onSubmit={handleSubmit}
						className="space-y-4"
					>
						{requires_api_key && (
							<div className="space-y-2">
								<Label
									htmlFor={`${slug}-api-key`}
									className="text-text-primary text-sm font-medium"
								>
									API key
								</Label>
								<Input
									id={`${slug}-api-key`}
									type="password"
									autoComplete="off"
									placeholder="Paste your API key"
									value={apiKey}
									onChange={e => setApiKey(e.target.value)}
								/>
							</div>
						)}

						{requires_base_url && (
							<div className="space-y-2">
								<Label
									htmlFor={`${slug}-base-url`}
									className="text-text-primary text-sm font-medium"
								>
									Base URL
								</Label>
								<Input
									id={`${slug}-base-url`}
									type="url"
									placeholder="http://localhost:11434"
									value={baseUrl}
									onChange={e => setBaseUrl(e.target.value)}
								/>
							</div>
						)}

						{requires_model_name && (
							<div className="space-y-2">
								<Label
									htmlFor={`${slug}-model`}
									className="text-text-primary text-sm font-medium"
								>
									Model
								</Label>
								<Input
									id={`${slug}-model`}
									type="text"
									placeholder="Enter model name"
									value={model}
									onChange={e => setModel(e.target.value)}
								/>
							</div>
						)}

						<DialogFooter className="pt-2">
							<Button
								type="button"
								variant="secondary"
								onClick={() => handleOpenChange(false)}
							>
								Cancel
							</Button>
							<Button type="submit">Save</Button>
						</DialogFooter>
					</form>
				</DialogContent>
			</Dialog>
		</>
	);
}
