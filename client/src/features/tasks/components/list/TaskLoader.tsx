import { TaskViewTitle } from './TaskViewTitle';
import { Skeleton } from '@/shared/ui/skeleton';

export const TaskLoader = () => {
	return (
		<div className="flex flex-col">
			<TaskViewTitle />

			<div className="flex w-full flex-col gap-2 pt-1">
				{Array.from({ length: 4 }).map((_, groupIndex) => (
					<div
						key={groupIndex}
						className="flex w-full flex-col"
					>
						<div className="border-border-subtle flex items-center gap-2 border-b px-2 py-2.5">
							<Skeleton className="size-4 rounded-md" />
							<Skeleton className="h-4 w-24 rounded-md" />
						</div>
						<div className="flex flex-col">
							{Array.from({ length: 3 }).map((_, taskIndex) => (
								<div
									key={taskIndex}
									className="border-border-subtle grid min-h-11 w-full grid-cols-12 items-center gap-2 border-b px-2 py-1.5"
								>
									<div className="col-span-7 flex items-center gap-2 pl-7">
										<Skeleton className="size-4 rounded-md" />
										<Skeleton className="h-4 w-2/5 rounded-md" />
									</div>
									<div className="col-span-2 px-2">
										<Skeleton className="h-4 w-16 rounded-md" />
									</div>
									<div className="col-span-2 px-2">
										<Skeleton className="h-5 w-14 rounded-md" />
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
