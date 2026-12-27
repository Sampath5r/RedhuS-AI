function ConfidenceMeter({

    confidence = 92

}){


    return (

        <div className="
        mt-4
        ">


            <div className="
            flex
            justify-between
            mb-2
            ">


                <span className="
                text-sm
                text-gray-500
                ">

                    AI Confidence

                </span>



                <span className="
                font-bold
                ">

                    {confidence}%

                </span>


            </div>





            <div className="
            h-3
            bg-gray-200
            rounded-full
            overflow-hidden
            ">


                <div

                className="
                h-full
                bg-gradient-to-r
                from-red-500
                to-orange-400
                rounded-full
                "

                style={{

                    width:`${confidence}%`

                }}

                />


            </div>


        </div>


    );


}


export default ConfidenceMeter;