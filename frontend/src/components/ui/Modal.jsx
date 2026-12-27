function Modal({children, close}){


    return (

        <div

        className="
        fixed
        inset-0

        bg-black/40

        flex
        items-center
        justify-center

        z-[100]

        "

        onClick={close}

        >



            <div


            className="
            bg-white

            rounded-3xl

            p-8

            w-full

            max-w-lg

            shadow-xl

            "

            onClick={
                e=>e.stopPropagation()
            }

            >


                {children}


            </div>



        </div>


    )


}


export default Modal;