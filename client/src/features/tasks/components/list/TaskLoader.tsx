import { TaskViewTitle } from './TaskViewTitle';
import { Skeleton } from '@/shared/ui/skeleton';

export const TaskLoader = () => {
	return (
		<div className="flex flex-col">
			<TaskViewTitle />

			<div className="mt-6 flex w-full flex-col space-y-8">
				{Array.from({ length: 3 }).map((_, groupIndex) => (
					<div
						key={groupIndex}
						className="flex w-full flex-col"
					>
						<div className="border-border-subtle flex items-center gap-2.5 border-b px-3 py-3">
							<Skeleton className="size-4 rounded-md" />
							<Skeleton className="h-5 w-28 rounded-md" />
							<Skeleton className="h-5 w-7 rounded-md" />
						</div>
						<div className="flex flex-col">
							{Array.from({ length: 3 }).map((_, taskIndex) => (
								<div
									key={taskIndex}
									className="border-border-subtle grid min-h-13 w-full grid-cols-12 items-center gap-4 border-b px-3 py-3.5"
								>
									<div className="col-span-6 flex items-center gap-3 pl-11">
										<Skeleton className="size-5 rounded-md" />
										<Skeleton className="h-5 w-2/5 rounded-md" />
									</div>
									<div className="col-span-3 px-2.5">
										<Skeleton className="h-4 w-24 rounded-md" />
									</div>
									<div className="col-span-2 px-2.5">
										<Skeleton className="h-6 w-16 rounded-md" />
									</div>
									<div className="col-span-1" />
								</div>
							))}
						</div>
					</div>
				))}
			</div>
		</div>
	);
};
