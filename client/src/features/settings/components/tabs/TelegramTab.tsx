'use client';

import { deleteAccount } from '../../api/deleteAccount';
import { getLink } from '../../api/getLink';
import { accountOptions } from '../../api/queries';
import { SettingsTabTitle } from '../SettingsTabTitle';
import { Badge } from '@/shared/ui/badge';
import { Button } from '@/shared/ui/button';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Loader, Send } from 'lucide-react';
import React, { useEffect } from 'react';
import { toast } from 'sonner';

export const TelegramTab: React.FC = () => {
	const queryClient = useQueryClient();
	const [isGeneratingLink, setIsGeneratingLink] = React.useState(false);

	useEffect(() => {
		if (!isGeneratingLink) {
			return;
		}

		const timeout = setTimeout(() => {
			setIsGeneratingLink(false);
		}, 15000);

		return () => clearTimeout(timeout);
	}, [isGeneratingLink]);

	const { data } = useQuery(accountOptions());

	const { mutateAsync: disconnectAccount } = useMutation({
		mutationKey: ['account'],
		mutationFn: deleteAccount,
		onSuccess: () => {
			queryClient.invalidateQueries({
				queryKey: accountOptions().queryKey,
			});
		},
	});

	const { mutate: generateLink } = useMutation({
		mutationFn: getLink,
		onSuccess: async response => {
			window.open(response.link, '_blank');
			setIsGeneratingLink(true);
		},
		onError() {
			toast.error('Something went wrong while generating a link. Try again');
		},
	});

	const telegramUsername = data?.data?.telegram_username;
	const isConnected = Boolean(telegramUsername);

	const handleDisconnect = () => {
		toast.promise(disconnectAccount, {
			loading: 'Disconnecting your account...',
			success: 'Your account is successfully disconnected',
			error: 'Something went wrong. Please try again',
		});
	};

	return (
		<section className="w-full">
			<SettingsTabTitle
				title="Telegram"
				subtitle="Connect your Telegram account to manage Nexus on the go."
			/>
			<div className="border-border-subtle bg-surface rounded-xl border p-5">
				<div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
					<div className="flex items-center gap-3.5">
						<div className="border-border-subtle bg-surface-hover flex size-10 shrink-0 items-center justify-center rounded-lg border">
							<Send className="text-text-muted size-5" />
						</div>

						<div className="space-y-0.5">
							<div className="flex items-center gap-2">
								<h3 className="text-text-primary text-sm font-semibold">Telegram</h3>
								{isConnected && <Badge variant="success">Connected</Badge>}
							</div>

							{isConnected ? (
								<p className="text-text-muted text-sm">
									Connected to <span className="text-text-primary font-medium">@{telegramUsername}</span>
								</p>
							) : (
								<p className="text-text-muted text-sm">Connect your Telegram account to use Nexus from Telegram.</p>
							)}
						</div>
					</div>

					{isConnected ? (
						<Button
							type="button"
							onClick={handleDisconnect}
							size="sm"
							variant="destructive"
						>
							Disconnect
						</Button>
					) : (
						<Button
							type="button"
							size="sm"
							disabled={isGeneratingLink}
							onClick={() => generateLink()}
						>
							{isGeneratingLink ? (
								<span className="flex items-center gap-1.5">
									<Loader className="size-4 animate-spin" />
									Connecting...
								</span>
							) : (
								<span>Connect Telegram</span>
							)}
						</Button>
					)}
				</div>
			</div>
		</section>
	);
};
