function Button({

    children,

    onClick,

    type="button",

    disabled=false

}){

    return(

        <button

            className="primary-btn"

            type={type}

            disabled={disabled}

            onClick={onClick}

        >

            {children}

        </button>

    )

}

export default Button;