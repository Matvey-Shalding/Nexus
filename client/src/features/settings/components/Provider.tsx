import { IProvider } from '../types/Provider';
import { Badge } from '@/shared/ui/badge';
import { Button } from '@/shared/ui/button';
import { Send } from 'lucide-react';

export function Provider({ name, description, user_providers }: IProvider) {
	const isConnected: boolean = user_providers.length != 0;
	return (
		<div className="rounded-xl border bg-card p-5">
			<div className="flex items-center justify-between gap-4">
				<div className="flex items-center gap-4">
					<div className="flex size-10 shrink-0 items-center justify-center rounded-lg border bg-muted">
						<Send className="size-5" />
					</div>

					<div>
						<h3 className="font-medium">{name}</h3>
						<p className="text-sm text-muted-foreground">{description}</p>
						<div className="flex items-center gap-x-2">
							<span className="text-xs text-muted-foreground">api key</span>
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
	);
}
