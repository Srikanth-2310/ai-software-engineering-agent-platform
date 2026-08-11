import "./../../styles/global.css";

function Input({
    type = "text",
    placeholder,
    value,
    onChange,
    icon,
    name,
    required = false,
}) {
    return (
        <div className="input-group">

            {icon && (
                <span className="input-icon">
                    <i>{icon}</i>
                </span>
            )}

            <input
                className="custom-input"
                type={type}
                placeholder={placeholder}
                value={value}
                onChange={onChange}
                name={name}
                required={required}
            />

        </div>
    );
}

export default Input;