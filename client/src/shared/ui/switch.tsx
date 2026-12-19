'use client';

import { cn } from '@/lib/utils';
import { Switch as SwitchPrimitive } from '@base-ui/react/switch';

function Switch({
	className,
	size = 'default',
	...props
}: SwitchPrimitive.Root.Props & {
	size?: 'sm' | 'default';
}) {
	return (
		<SwitchPrimitive.Root
			data-slot="switch"
			data-size={size}
			className={cn(
				'peer group/switch border-border-subtle bg-surface-hover focus-visible:border-accent focus-visible:ring-accent/30 aria-invalid:border-danger aria-invalid:ring-danger/25 data-checked:border-accent data-checked:bg-accent relative inline-flex shrink-0 items-center rounded-full border transition-colors outline-none after:absolute after:-inset-x-3 after:-inset-y-2 focus-visible:ring-2 aria-invalid:ring-2 data-disabled:cursor-not-allowed data-disabled:opacity-50 data-[size=default]:h-5 data-[size=default]:w-9 data-[size=sm]:h-4 data-[size=sm]:w-7',
				className,
			)}
			{...props}
		>
			<SwitchPrimitive.Thumb
				data-slot="switch-thumb"
				className="bg-text-primary data-checked:bg-accent-foreground pointer-events-none block rounded-full shadow-sm ring-0 transition-transform group-data-[size=default]/switch:size-3.5 group-data-[size=sm]/switch:size-3 data-checked:translate-x-4 data-unchecked:translate-x-0.5 group-data-[size=sm]/switch:data-checked:translate-x-3"
			/>
		</SwitchPrimitive.Root>
	);
}

export { Switch };
