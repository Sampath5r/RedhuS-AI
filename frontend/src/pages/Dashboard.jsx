import Card from "../components/ui/Card";


function Dashboard(){


    return (

        <div>


            <h1 className="
            text-4xl
            font-bold
            mb-8
            ">
                Dashboard
            </h1>



            <div className="
            grid
            grid-cols-1
            md:grid-cols-2
            xl:grid-cols-4
            gap-6
            ">


                <Card
                    title="Total Tickets"
                    value="05"
                    icon="🎫"
                />


                <Card
                    title="AI Resolved"
                    value="01"
                    icon="🤖"
                />


                <Card
                    title="Open Issues"
                    value="04"
                    icon="🟡"
                />


                <Card
                    title="Critical"
                    value="2"
                    icon="🔴"
                />


            </div>



            <div className="
            mt-8
            bg-white
            rounded-2xl
            p-6
            shadow-sm
            border
            border-gray-100
            ">


                <h2 className="
                text-xl
                font-bold
                mb-4
                ">
                    AI Shelf
                </h2>



                <ul className="
                space-y-3
                text-gray-600
                ">

                    <li>
                    🤖 Network issues detected automatically
                    </li>


                    <li>
                    🔍 Duplicate tickets identified
                    </li>


                    <li>
                    📚 Knowledge base updated
                    </li>


                </ul>


            </div>


        </div>

    )

}


export default Dashboard;