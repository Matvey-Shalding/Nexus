import { Skeleton } from '@/shared/ui/skeleton';

export const TaskLoader = () => {
	return (
		<div className="flex gap-5 overflow-x-auto pb-4">
			{Array.from({ length: 4 }).map((_, columnIndex) => (
				<div
					key={columnIndex}
					className="border-border-subtle bg-surface/40 flex h-fit w-80 shrink-0 flex-col space-y-3 rounded-xl border p-3.5"
				>
					<div className="flex items-center gap-2.5 px-0.5 py-0.5">
						<Skeleton className="size-4 rounded-md" />
						<Skeleton className="h-5 w-24 rounded-md" />
						<Skeleton className="h-5 w-7 rounded-md" />
					</div>
					<div className="flex flex-col gap-3">
						{Array.from({ length: 4 }).map((_, taskIndex) => (
							<div
								key={taskIndex}
								className="border-border-subtle bg-surface flex w-full flex-col space-y-3 rounded-xl border p-4"
							>
								<div className="flex items-center gap-2.5">
									<Skeleton className="size-5 rounded-md" />
									<Skeleton className="h-5 w-3/4 rounded-md" />
								</div>
								<div className="flex items-center gap-2">
									<Skeleton className="h-5 w-20 rounded-md" />
									<Skeleton className="h-6 w-16 rounded-md" />
								</div>
							</div>
						))}
					</div>
				</div>
			))}
		</div>
	);
};
