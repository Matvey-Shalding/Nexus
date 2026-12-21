import { Skeleton } from '@/shared/ui/skeleton';

export function ProviderSkeleton() {
	return (
		<div className="border-border-subtle bg-surface flex items-center justify-between gap-5 rounded-xl border p-6">
			<div className="flex items-center gap-4">
				<Skeleton className="size-12 rounded-xl" />
				<div className="space-y-2.5">
					<Skeleton className="h-5 w-32" />
					<Skeleton className="h-4 w-72" />
				</div>
			</div>
			<Skeleton className="h-10 w-36 rounded-lg" />
		</div>
	);
}
