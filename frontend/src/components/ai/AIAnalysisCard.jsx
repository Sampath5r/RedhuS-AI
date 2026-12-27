import {
    Sparkles,
    CircleCheck
} from "lucide-react";



function AIAnalysisCard({

    aiData={}

}){


    return (

        <div className="
        bg-white
        rounded-3xl
        border
        shadow-sm
        p-6
        ">



            <div className="
            flex
            items-center
            gap-3
            mb-5
            ">


                <Sparkles
                className="text-red-600"
                />


                <h2 className="
                text-xl
                font-bold
                ">

                    AI Analysis

                </h2>


            </div>







            <div className="
            bg-red-50
            rounded-2xl
            p-5
            mb-5
            ">


                <h3 className="
                font-bold
                mb-2
                ">

                    Detected Issue

                </h3>


                <p className="
                text-gray-700
                ">


                    {aiData.issue || "-"}


                </p>


            </div>









            <h3 className="
            font-bold
            mb-3
            ">

                Troubleshooting Steps

            </h3>






            <div className="
            space-y-3
            ">


            {

            aiData.troubleshooting_steps?.map(

                (step,index)=>(


                    <div

                    key={index}

                    className="
                    flex
                    gap-3
                    items-start
                    ">


                        <CircleCheck

                        size={18}

                        className="text-green-500 mt-1"

                        />



                        <p>

                            {step}

                        </p>



                    </div>


                )


            )

            }


            </div>









            <div className="
            bg-gray-50
            rounded-2xl
            p-5
            mt-6
            ">


                <h3 className="
                font-bold
                mb-2
                ">

                    AI Resolution

                </h3>



                <p className="
                text-gray-700
                ">

                    {aiData.resolution || "-"}

                </p>


            </div>




        </div>


    );


}



export default AIAnalysisCard;