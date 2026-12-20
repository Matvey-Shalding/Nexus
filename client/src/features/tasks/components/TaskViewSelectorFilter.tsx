import { cn } from '@/lib/utils';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/shared/ui/select';
import { LucideIcon } from 'lucide-react';

interface FilterSelectProps<T extends string> {
	title: string;
	icon: LucideIcon;
	value: T;
	onChange: (value: T) => void;
	options: readonly { label: string; value: T }[];
}

export const TaskViewSelectorFilter = <T extends string>({
	title,
	icon: Icon,
	value,
	onChange,
	options,
}: FilterSelectProps<T>) => {
	const handleSelect = (nextValue: T | null) => {
		if (nextValue) {
			onChange(nextValue);
		}
	};

	return (
		<div className="flex flex-col gap-1.5">
			<span className="text-text-muted px-0.5 text-xs font-medium">{title}</span>

			<Select
				items={options}
				value={value}
				onValueChange={handleSelect}
			>
				<SelectTrigger
					className={cn(
						'h-11 w-full rounded-lg',
						'border-border-subtle bg-canvas',
						'transition-colors',
						'hover:border-border-strong hover:bg-surface-hover',
					)}
				>
					<div className="flex min-w-0 items-center gap-2.5">
						<Icon className="text-text-subtle size-4 shrink-0" />
						<SelectValue />
					</div>
				</SelectTrigger>

				<SelectContent
					sideOffset={6}
					alignItemWithTrigger={false}
				>
					{options.map(option => (
						<SelectItem
							key={option.value}
							value={option.value}
							className="py-2"
						>
							{option.label}
						</SelectItem>
					))}
				</SelectContent>
			</Select>
		</div>
	);
};
