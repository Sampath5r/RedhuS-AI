function Button({
    children,
    onClick
}) {


    return (

        <button

            onClick={onClick}

            className="
            bg-red-600
            text-white
            px-5
            py-3
            rounded-xl
            font-semibold
            hover:bg-red-700
            transition
            duration-200
            "

        >

            {children}

        </button>

    )

}


export default Button;