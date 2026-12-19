import { Skeleton } from '@/shared/ui/skeleton';

export const TaskLoader = () => {
	return (
		<div className="flex gap-4 overflow-x-auto pb-4">
			{Array.from({ length: 4 }).map((_, columnIndex) => (
				<div
					key={columnIndex}
					className="border-border-subtle bg-surface/40 flex min-w-72 flex-1 flex-col gap-3 rounded-xl border p-3"
				>
					<div className="flex items-center gap-2 px-1 py-0.5">
						<Skeleton className="h-4 w-24 rounded-md" />
						<Skeleton className="h-3.5 w-5 rounded-md" />
					</div>
					<div className="flex flex-col gap-2.5">
						{Array.from({ length: 4 }).map((_, taskIndex) => (
							<div
								key={taskIndex}
								className="border-border-subtle bg-surface flex w-full flex-col gap-3 rounded-xl border p-3"
							>
								<div className="flex items-center gap-2">
									<Skeleton className="size-4 rounded-md" />
									<Skeleton className="h-4 w-3/4 rounded-md" />
								</div>
								<div className="flex items-center gap-2 pl-6">
									<Skeleton className="h-4 w-14 rounded-md" />
									<Skeleton className="h-5 w-12 rounded-md" />
								</div>
							</div>
						))}
					</div>
				</div>
			))}
		</div>
	);
};
