import { Calendar as CalendarBase } from '../ui/calendar';
import React from 'react';
import { OnSelectHandler } from 'react-day-picker';

interface Props {
	selected: Date | undefined;
	onSelect: OnSelectHandler<Date | undefined>;
}
export const Calendar: React.FC<Props> = ({ selected, onSelect }) => {
	return (
		<CalendarBase
			selected={selected}
			onSelect={onSelect}
			disabled={{ before: new Date() }}
			fixedWeeks
			captionLayout="dropdown"
			weekStartsOn={1}
			showOutsideDays
			mode="single"
			classNames={{
				day_button:
					'transition-colors duration-150 hover:bg-surface-hover hover:text-text-primary font-medium size-8 rounded-md data-[selected-single=true]:bg-accent! data-[selected-single=true]:text-accent-foreground! data-[selected-single=true]:hover:bg-accent-hover!',
				outside: 'pointer-events-none text-text-subtle/40',
				today: 'rounded-md bg-surface-hover font-semibold text-text-primary',
			}}
		/>
	);
};
