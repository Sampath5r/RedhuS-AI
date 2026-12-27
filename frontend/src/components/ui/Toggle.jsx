function Toggle({
    enabled,
    setEnabled
}) {

    return (

        <button

            type="button"

            onClick={() => setEnabled(!enabled)}

            aria-label={
                enabled
                    ? "Switch to light mode"
                    : "Switch to dark mode"
            }

            aria-pressed={enabled}

            className={`
                relative
                w-12
                h-6
                rounded-full
                flex
                items-center
                px-1
                transition-all
                duration-300
                ease-in-out
                focus:outline-none
                focus:ring-2
                focus:ring-red-500
                focus:ring-offset-2
                dark:focus:ring-offset-slate-900

                ${
                    enabled
                        ? "bg-red-600"
                        : "bg-slate-300 dark:bg-slate-600"
                }
            `}

        >

            <div

                className={`
                    w-4
                    h-4
                    bg-white
                    rounded-full
                    shadow-md
                    transform
                    transition-transform
                    duration-300

                    ${
                        enabled
                            ? "translate-x-6"
                            : "translate-x-0"
                    }
                `}

            />

        </button>

    );

}


export default Toggle;