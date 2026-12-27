'use client';

import { useTestConnection } from '../hooks/useTestConnection';
import { cn } from '@/lib/utils';
import { Button } from '@/shared/ui/button';
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle } from '@/shared/ui/dialog';
import { Separator } from '@/shared/ui/separator';
import { Skeleton } from '@/shared/ui/skeleton';
import { AlertCircle, BadgeCheck, Clock, Loader2, RotateCw, X } from 'lucide-react';
import { useEffect } from 'react';

interface Props {
	isOpen: boolean;
	setIsOpen: (isOpen: boolean) => void;
	providerId: number;
	name: string;
	iconPath: string;
}
export function TestConnectionDialog({ isOpen, setIsOpen, providerId, name, iconPath }: Props) {
	const { runTest, data, isPending, isRequestError, reset } = useTestConnection(providerId);

	useEffect(() => {
		if (isOpen) {
			runTest();
		} else {
			reset();
		}
	}, [isOpen, runTest, reset]);

	const isLoading = isPending || (!data && !isRequestError);
	const isSuccess = !isLoading && Boolean(data?.is_success);
	const isError = !isLoading && !isSuccess;

	const errorTitle = data?.error;
	const errorMessage = data?.error_message ?? 'Could not reach Nexus server. Please try again.';

	return (
		<Dialog
			open={isOpen}
			onOpenChange={setIsOpen}
		>
			<DialogContent
				showCloseButton={false}
				className="max-w-md gap-4 p-5"
			>
				<div className="flex items-center justify-between gap-3">
					<div className="flex min-w-0 items-center gap-3">
						<div className="border-border-subtle bg-surface-hover flex size-10 shrink-0 items-center justify-center rounded-lg border">
							<img
								src={iconPath}
								alt={`${name} icon`}
								className="size-5 object-contain"
							/>
						</div>
						<DialogHeader className="min-w-0 gap-y-0.5 pr-0">
							<DialogTitle className="truncate text-base">{name}</DialogTitle>
							<DialogDescription className="text-xs">Connection test</DialogDescription>
						</DialogHeader>
					</div>

					<Button
						type="button"
						variant="ghost"
						size="icon-sm"
						onClick={() => setIsOpen(false)}
						aria-label="Close dialog"
						className="text-text-muted hover:text-text-primary shrink-0"
					>
						<X className="size-4" />
					</Button>
				</div>

				<Separator />

				<div className="space-y-3">
					{isLoading && (
						<div
							role="status"
							className="border-border-subtle bg-canvas/60 flex items-start gap-3 rounded-xl border p-4"
						>
							<Loader2 className="text-accent mt-0.5 size-5 shrink-0 animate-spin" />
							<div className="min-w-0 space-y-0.5">
								<p className="text-text-primary text-sm font-medium">Testing connection…</p>
								<p className="text-text-muted text-sm">Verifying credentials and endpoint reachability.</p>
							</div>
						</div>
					)}

					{isSuccess && (
						<div
							role="status"
							className="border-success/25 bg-success-subtle flex items-start gap-3 rounded-xl border p-4"
						>
							<BadgeCheck className="text-success mt-0.5 size-5 shrink-0" />
							<div className="min-w-0 space-y-0.5">
								<p className="text-text-primary text-sm font-medium">Connection verified</p>
								<p className="text-text-primary/75 text-sm">Successfully authenticated and responded.</p>
							</div>
						</div>
					)}

					{isError && (
						<div
							role="alert"
							className="border-danger/25 bg-danger-subtle flex items-center gap-3 rounded-xl border p-4"
						>
							<AlertCircle className="text-danger mt-0.5 size-5 shrink-0" />
							<p className="text-text-primary/75 text-sm">{errorMessage}</p>
						</div>
					)}

					<div className="flex items-center justify-between px-1 text-xs">
						<span className="text-text-muted inline-flex items-center gap-1.5">
							<Clock className="text-text-subtle size-3.5" />
							Latency
						</span>

						{isLoading ? (
							<Skeleton className="h-4 w-14" />
						) : data ? (
							<span className="text-text-primary font-mono font-medium tabular-nums">
								{data.latency_milliseconds} ms
							</span>
						) : (
							<span className="text-text-subtle font-mono">—</span>
						)}
					</div>
				</div>

				<div className="flex items-center justify-end gap-2 pt-1">
					<Button
						type="button"
						size="sm"
						variant="secondary"
						disabled={isPending}
						onClick={() => runTest()}
					>
						<RotateCw className={cn('size-3.5', isPending && 'animate-spin')} />
						<span>Retest</span>
					</Button>
					<Button
						type="button"
						size="sm"
						onClick={() => setIsOpen(false)}
					>
						Close
					</Button>
				</div>
			</DialogContent>
		</Dialog>
	);
}
