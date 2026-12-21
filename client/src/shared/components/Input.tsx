'use client';

import { Field, FieldError, FieldLabel } from '@/shared/ui/field';
import { InputGroup, InputGroupInput } from '@/shared/ui/input-group';
import { Eye, EyeOff } from 'lucide-react';
import { ComponentProps, ReactNode, useId, useState } from 'react';

export interface InputFieldProps extends ComponentProps<typeof InputGroupInput> {
	label: string;
	error?: string;
	showVisibilityToggle?: boolean;
	children?: ReactNode; // adornment
}

export function Input({
	label,
	error,
	showVisibilityToggle = false,
	children,
	id,
	type,
	...inputProps
}: InputFieldProps) {
	const generatedId = useId();
	const inputId = id ?? generatedId;
	const [isVisible, setIsVisible] = useState(false);

	const isInvalid = Boolean(error);
	const resolvedType = showVisibilityToggle ? (isVisible ? 'text' : 'password') : type;

	return (
		<Field data-invalid={isInvalid}>
			<FieldLabel htmlFor={inputId}>{label}</FieldLabel>
			<InputGroup>
				<InputGroupInput
					{...inputProps}
					id={inputId}
					type={resolvedType}
					aria-invalid={isInvalid}
				/>
				{children}
				{showVisibilityToggle && (
					<button
						type="button"
						aria-label={isVisible ? `Hide ${label.toLowerCase()}` : `Show ${label.toLowerCase()}`}
						onClick={() => setIsVisible(prev => !prev)}
						className="text-text-subtle hover:bg-surface-hover hover:text-text-primary focus-visible:ring-accent mr-1.5 flex items-center justify-center rounded-md p-1.5 transition-colors focus-visible:ring-2 focus-visible:outline-none active:scale-95"
					>
						{isVisible ? <Eye className="size-4.5" /> : <EyeOff className="size-4.5" />}
					</button>
				)}
			</InputGroup>
			{isInvalid && <FieldError errors={[{ message: error }]} />}
		</Field>
	);
}
