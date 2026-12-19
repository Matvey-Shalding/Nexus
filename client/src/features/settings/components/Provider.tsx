'use client';

import { IProvider } from '../types/Provider';
import { Badge } from '@/shared/ui/badge';
import { Button } from '@/shared/ui/button';
import { Input } from '@/shared/ui/input';
import { Label } from '@/shared/ui/label';
import { Cpu } from 'lucide-react';
import { AnimatePresence, motion } from 'motion/react';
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

	const [iconFailed, setIconFailed] = useState(false);
	const [isExpanded, setIsExpanded] = useState(false);
	const [apiKey, setApiKey] = useState('');
	const [baseUrl, setBaseUrl] = useState(activeConfig?.base_url ?? '');
	const [model, setModel] = useState(activeConfig?.model ?? '');

	const connectLabel = requires_api_key ? 'Connect API key' : 'Connect endpoint';

	const handleCancel = () => {
		setIsExpanded(false);
		setApiKey('');
		setBaseUrl(activeConfig?.base_url ?? '');
		setModel(activeConfig?.model ?? '');
	};

	const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
		event.preventDefault();
		onSave?.({
			...(requires_api_key ? { api_key: apiKey } : {}),
			...(requires_base_url ? { base_url: baseUrl } : {}),
			...(requires_model_name ? { model } : {}),
		});
	};

	return (
		<div className="border-border-subtle bg-surface overflow-hidden rounded-xl border p-5">
			<div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
				<div className="flex min-w-0 items-start gap-3.5 sm:items-center">
					<div className="border-border-subtle bg-surface-hover flex size-10 shrink-0 items-center justify-center overflow-hidden rounded-lg border">
						{icon_path && !iconFailed ? (
							// eslint-disable-next-line @next/next/no-img-element
							<img
								src={icon_path}
								alt={`${name} icon`}
								className="size-5 object-contain"
								onError={() => setIconFailed(true)}
							/>
						) : (
							<Cpu className="text-text-muted size-5" />
						)}
					</div>

					<div className="min-w-0 space-y-1">
						<div className="flex flex-wrap items-center gap-2">
							<h3 className="text-text-primary text-sm font-semibold">{name}</h3>
							{isConnected && (
								<>
									<Badge variant="success">Connected</Badge>
									<span className="text-text-muted inline-flex items-center gap-1.5 text-xs">
										<span className="bg-success size-2 rounded-full" />
										Active
									</span>
								</>
							)}
						</div>
						<p className="text-text-muted text-sm">{description}</p>
						{isConnected && keyHint && <p className="text-text-subtle font-mono text-xs">{keyHint}</p>}
					</div>
				</div>

				<div className="flex shrink-0 items-center gap-2 self-end sm:self-center">
					{isConnected ? (
						<>
							<Button
								type="button"
								variant="outline"
								size="sm"
							>
								Test connection
							</Button>
							<Button
								type="button"
								variant="secondary"
								size="sm"
							>
								Disconnect
							</Button>
						</>
					) : (
						<Button
							type="button"
							size="sm"
							onClick={() => setIsExpanded(prev => !prev)}
							aria-expanded={isExpanded}
						>
							{connectLabel}
						</Button>
					)}
				</div>
			</div>

			<AnimatePresence initial={false}>
				{isExpanded && !isConnected && (
					<motion.form
						key="provider-form"
						initial={{ height: 0, opacity: 0 }}
						animate={{ height: 'auto', opacity: 1 }}
						exit={{ height: 0, opacity: 0 }}
						transition={{ duration: 0.2, ease: 'easeOut' }}
						onSubmit={handleSubmit}
						className="overflow-hidden"
					>
						<div className="border-border-subtle mt-4 space-y-4 border-t pt-4">
							{requires_api_key && (
								<div className="space-y-1.5">
									<Label htmlFor={`${slug}-api-key`}>API key</Label>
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
								<div className="space-y-1.5">
									<Label htmlFor={`${slug}-base-url`}>Base URL</Label>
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
								<div className="space-y-1.5">
									<Label htmlFor={`${slug}-model`}>Model</Label>
									<Input
										id={`${slug}-model`}
										type="text"
										placeholder="Enter model name"
										value={model}
										onChange={e => setModel(e.target.value)}
									/>
								</div>
							)}

							<div className="flex items-center justify-end gap-2 pt-1">
								<Button
									type="button"
									variant="secondary"
									size="sm"
									onClick={handleCancel}
								>
									Cancel
								</Button>
								<Button
									type="submit"
									size="sm"
								>
									Save
								</Button>
							</div>
						</div>
					</motion.form>
				)}
			</AnimatePresence>
		</div>
	);
}
