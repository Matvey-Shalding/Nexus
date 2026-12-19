import { cn } from '@/lib/utils';
import * as React from 'react';

function Textarea({ className, ...props }: React.ComponentProps<'textarea'>) {
	return (
		<textarea
			data-slot="textarea"
			className={cn(
				'border-border-subtle bg-surface text-text-primary placeholder:text-text-subtle focus-visible:border-border-strong focus-visible:ring-accent/30 aria-invalid:border-danger aria-invalid:ring-danger/25 flex field-sizing-content w-full resize-none overflow-hidden rounded-md border px-3 py-2 text-sm transition-colors outline-none focus-visible:ring-2 disabled:cursor-not-allowed disabled:opacity-50 aria-invalid:ring-2',
				className,
			)}
			{...props}
		/>
	);
}

export { Textarea };
