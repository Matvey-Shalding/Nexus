import { cn } from '@/lib/utils';
import { Input as InputPrimitive } from '@base-ui/react/input';
import * as React from 'react';

function Input({ className, type, ...props }: React.ComponentProps<'input'>) {
	return (
		<InputPrimitive
			type={type}
			data-slot="input"
			className={cn(
				'border-border-subtle bg-surface text-text-primary placeholder:text-text-subtle focus-visible:border-border-strong focus-visible:ring-accent/30 aria-invalid:border-danger aria-invalid:ring-danger/25 h-11 w-full min-w-0 rounded-md border px-3.5 py-2 text-sm transition-colors outline-none file:inline-flex file:h-7 file:border-0 file:bg-transparent file:text-sm file:font-medium file:text-text-primary focus-visible:ring-2 disabled:pointer-events-none disabled:cursor-not-allowed disabled:opacity-50 aria-invalid:ring-2',
				className,
			)}
			{...props}
		/>
	);
}

export { Input };
