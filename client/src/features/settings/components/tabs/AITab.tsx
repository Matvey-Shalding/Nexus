import { SettingsTabTitle } from '../SettingsTabTitle';
import { Alert, AlertDescription } from '@/shared/ui/alert';
import { Badge } from '@/shared/ui/badge';
import { Button } from '@/shared/ui/button';
import { TabsContent } from '@/shared/ui/tabs';
import { Lock, Send } from 'lucide-react';
import React from 'react';

interface Props {
	className?: string;
}
export const AITab: React.FC<Props> = ({}) => {
	const isConnected = true;
	const apiKey = 'asjha;lhjagl;jgakl;ja';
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
				<div className="rounded-xl border bg-card p-5">
					<div className="flex items-center justify-between gap-4">
						<div className="flex items-center gap-4">
							<div className="flex size-10 shrink-0 items-center justify-center rounded-lg border bg-muted">
								<Send className="size-5" />
							</div>

							<div>
								<h3 className="font-medium">Google Gemini</h3>
								<p className="text-sm text-muted-foreground">Power nexus with google gemini models</p>
								<div className="flex items-center gap-x-2">
									<span className="text-xs text-muted-foreground">{apiKey}</span>
									<Badge className="bg-green-400/15 text-green-600 text-xs">Connected</Badge>
									<div className="flex items-center gap-x-1">
										<div className="bg-green-600 rounded-full size-3"></div>
										<span className="text-xs">Active</span>
									</div>
								</div>
							</div>
						</div>

						{isConnected ? (
							<div className="flex flex-col gap-y-2">
								<Button
									className="self-end"
									variant="outline"
								>
									Test connection
								</Button>

								<Button
									className="self-end"
									variant="secondary"
								>
									Disconnect
								</Button>
							</div>
						) : (
							<Button size="lg">Connect API key</Button>
						)}
					</div>
				</div>
			</div>
		</TabsContent>
	);
};
