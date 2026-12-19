'use client';

import { providerOptions } from '../../api/queries';
import { Provider } from '../Provider';
import { SettingsTabTitle } from '../SettingsTabTitle';
import { Alert, AlertDescription } from '@/shared/ui/alert';
import { TabsContent } from '@/shared/ui/tabs';
import { useQuery } from '@tanstack/react-query';
import { Lock } from 'lucide-react';
import React from 'react';

interface Props {
	className?: string;
}
export const AITab: React.FC<Props> = ({}) => {
	const { data: providers } = useQuery(providerOptions());

	if (!providers) {
		return;
	}

	return (
		<TabsContent value="ai">
			<SettingsTabTitle
				title="AI"
				subtitle="Manage AI assistant settings."
			/>
			<div className="flex flex-col gap-y-4">
				<Alert className="flex items-center gap-x-4">
					<div className="flex size-8 shrink-0 items-center justify-center rounded-lg border bg-muted">
						<Lock className="size-4" />
					</div>
					<AlertDescription>
						Encrypted at rest - your API keys are encrypted securely using AES-256 and never stored in plain text. All
						requests route directly to the model providers
					</AlertDescription>
				</Alert>
				{providers.map(provider => (
					<Provider
						key={provider.slug}
						{...provider}
					/>
				))}
			</div>
		</TabsContent>
	);
};
