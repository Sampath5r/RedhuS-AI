function Card({ 
    title, 
    value, 
    icon 
}) {

    return (

        <div
            className="
            bg-white
            rounded-2xl
            p-6
            shadow-sm
            border
            border-gray-100
            hover:shadow-md
            transition-all
            duration-200
            "
        >

            <div className="flex justify-between items-center">


                <div>

                    <p className="
                    text-gray-500
                    text-sm
                    ">
                        {title}
                    </p>


                    <h2 className="
                    text-3xl
                    font-bold
                    mt-2
                    text-gray-900
                    ">
                        {value}
                    </h2>

                </div>


                <div className="
                text-3xl
                bg-red-50
                p-3
                rounded-xl
                ">
                    {icon}
                </div>


            </div>


        </div>

    )

}


export default Card;