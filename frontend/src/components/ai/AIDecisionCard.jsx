import {
    Brain,
    CheckCircle
} from "lucide-react";


import ConfidenceMeter from "./ConfidenceMeter";



function AIDecisionCard({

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


                <Brain

                className="text-red-600"

                />


                <h2 className="
                text-xl
                font-bold
                ">

                    AI Decision Engine

                </h2>


            </div>






            <div className="
            bg-red-50
            rounded-2xl
            p-5
            ">


                <p className="
                text-sm
                text-gray-500
                ">

                    Understanding Issue

                </p>



                <p className="
                font-bold
                mt-2
                ">

                    {aiData.issue}

                </p>


            </div>







            <div className="
            mt-5
            space-y-3
            ">


                <div>


                    <span className="
                    text-gray-500
                    ">

                    Category

                    </span>


                    <p className="font-bold">

                        {aiData.category}

                    </p>


                </div>




                <div>


                    <span className="
                    text-gray-500
                    ">

                    AI Decision

                    </span>


                    <p className="
                    font-bold
                    flex
                    gap-2
                    items-center
                    ">


                        <CheckCircle

                        size={18}

                        className="text-green-500"

                        />


                        Generated Successfully


                    </p>


                </div>


            </div>





            <ConfidenceMeter/>


        </div>

    );


}


export default AIDecisionCard;