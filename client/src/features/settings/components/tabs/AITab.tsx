'use client';

import { providerOptions } from '../../api/queries';
import { Provider } from '../Provider';
import { SettingsTabTitle } from '../SettingsTabTitle';
import { Alert, AlertDescription } from '@/shared/ui/alert';
import { Skeleton } from '@/shared/ui/skeleton';
import { useQuery } from '@tanstack/react-query';
import { Lock } from 'lucide-react';
import React from 'react';

export const AITab: React.FC = () => {
	const { data: providers, isPending } = useQuery(providerOptions());

	return (
		<section className="w-full space-y-6">
			<SettingsTabTitle
				title="AI"
				subtitle="Manage AI providers and model connections."
			/>

			<div className="flex flex-col gap-5">
				<Alert className="flex items-center gap-3 p-4">
					<div className="border-border-subtle bg-surface-hover flex size-10 shrink-0 items-center justify-center rounded-lg border">
						<Lock className="text-text-muted size-5" />
					</div>
					<AlertDescription className="text-sm leading-relaxed">
						Your credentials are encrypted at rest and never stored in plain text. Requests route directly to your
						configured providers.
					</AlertDescription>
				</Alert>

				{isPending ? (
					<div className="flex flex-col gap-4">
						{Array.from({ length: 3 }).map((_, index) => (
							<div
								key={index}
								className="border-border-subtle bg-surface flex items-center justify-between gap-5 rounded-xl border p-6"
							>
								<div className="flex items-center gap-4">
									<Skeleton className="size-12 rounded-xl" />
									<div className="space-y-2.5">
										<Skeleton className="h-5 w-32" />
										<Skeleton className="h-4 w-72" />
									</div>
								</div>
								<Skeleton className="h-10 w-36 rounded-lg" />
							</div>
						))}
					</div>
				) : !providers || providers.length === 0 ? (
					<div className="border-border-subtle bg-surface text-text-muted rounded-xl border p-6 text-sm">
						No AI providers are available right now.
					</div>
				) : (
					<div className="flex flex-col gap-4">
						{providers.map(provider => (
							<Provider
								key={provider.slug}
								{...provider}
							/>
						))}
					</div>
				)}
			</div>
		</section>
	);
};
