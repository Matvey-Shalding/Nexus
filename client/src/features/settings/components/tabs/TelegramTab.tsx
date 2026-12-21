'use client';

import { telegramAccountOptions } from '../../api/queries';
import { deleteTelegramAccount } from '../../api/telegram/deleteTelegramAccount';
import { getLink } from '../../api/telegram/getLink';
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

	const { data } = useQuery(telegramAccountOptions());

	const { mutateAsync: disconnectAccount } = useMutation({
		mutationKey: [telegramAccountOptions().queryKey],
		mutationFn: deleteTelegramAccount,
		onSuccess: () => {
			queryClient.invalidateQueries({
				queryKey: telegramAccountOptions().queryKey,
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
		<section className="w-full space-y-6">
			<SettingsTabTitle
				title="Telegram"
				subtitle="Connect your Telegram account to manage Nexus on the go."
			/>
			<div className="border-border-subtle bg-surface rounded-xl border p-6">
				<div className="flex flex-col gap-5 sm:flex-row sm:items-center sm:justify-between">
					<div className="flex items-center gap-4">
						<div className="border-border-subtle bg-surface-hover flex size-12 shrink-0 items-center justify-center rounded-xl border">
							<Send className="text-text-muted size-6" />
						</div>

						<div className="space-y-1">
							<div className="flex items-center gap-2.5">
								<h3 className="text-text-primary text-base font-semibold">Telegram</h3>
								{isConnected && (
									<Badge
										variant="success"
										className="h-auto px-2.5 py-1 text-xs font-medium"
									>
										Connected
									</Badge>
								)}
							</div>

							{isConnected ? (
								<p className="text-text-muted text-sm leading-relaxed">
									Connected to <span className="text-text-primary font-medium">@{telegramUsername}</span>
								</p>
							) : (
								<p className="text-text-muted text-sm leading-relaxed">
									Connect your Telegram account to use Nexus from Telegram.
								</p>
							)}
						</div>
					</div>

					{isConnected ? (
						<Button
							type="button"
							onClick={handleDisconnect}
							variant="destructive"
						>
							Disconnect
						</Button>
					) : (
						<Button
							type="button"
							disabled={isGeneratingLink}
							onClick={() => generateLink()}
						>
							{isGeneratingLink ? (
								<span className="flex items-center gap-2">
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
