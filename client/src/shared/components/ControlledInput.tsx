'use client';

import { Input, InputFieldProps } from './Input';
import type { Control, FieldValues, Path } from 'react-hook-form';
import { Controller } from 'react-hook-form';

type ControlledProps = 'name' | 'value' | 'defaultValue' | 'onChange' | 'onBlur' | 'error';

interface FormInputProps<T extends FieldValues> extends Omit<InputFieldProps, ControlledProps> {
	fieldName: Path<T>;
	control: Control<T>;
}

export function ControlledInput<T extends FieldValues>({
	fieldName,
	control,
	disabled,
	...uiProps
}: FormInputProps<T>) {
	return (
		<Controller
			name={fieldName}
			control={control}
			disabled={disabled}
			render={({ field, fieldState }) => (
				<Input
					{...uiProps}
					{...field}
					error={fieldState.error?.message}
				/>
			)}
		/>
	);
}
