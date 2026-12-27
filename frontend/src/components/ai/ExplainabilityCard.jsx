import {
    Brain,
    Lightbulb,
    Database,
    Activity
} from "lucide-react";



function ExplainabilityCard({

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
            mb-6
            ">


                <Brain

                className="text-purple-600"

                />


                <h2 className="
                text-xl
                font-bold
                ">

                    Why AI Decided This

                </h2>


            </div>





            <div className="
            space-y-5
            ">



                <ReasonItem

                icon={<Activity size={18}/>}

                title="Issue Understanding"

                text={
                    `AI detected this issue as:
                    ${aiData.issue}`
                }

                />





                <ReasonItem

                icon={<Database size={18}/>}

                title="Knowledge Base Matching"

                text="
                Similar knowledge documents were
                retrieved using Vector RAG similarity search.
                "

                />






                <ReasonItem

                icon={<Lightbulb size={18}/>}

                title="Resolution Reasoning"

                text={
                    aiData.resolution
                }

                />



            </div>



        </div>

    );

}



function ReasonItem({

    icon,

    title,

    text

}){


    return (

        <div className="
        flex
        gap-4
        bg-gray-50
        rounded-2xl
        p-4
        ">



            <div className="
            text-purple-600
            mt-1
            ">

                {icon}

            </div>





            <div>


                <h3 className="
                font-bold
                ">

                    {title}

                </h3>



                <p className="
                text-sm
                text-gray-600
                mt-1
                ">

                    {text}

                </p>


            </div>



        </div>

    );


}


export default ExplainabilityCard;