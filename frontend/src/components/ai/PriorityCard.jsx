import {
    AlertTriangle
} from "lucide-react";


function PriorityCard({priority}){


return (

<div className="
bg-white
rounded-3xl
p-6
border
shadow-sm
">


<div className="
flex
items-center
gap-3
">


<AlertTriangle
className="text-red-600"
/>


<h2 className="
font-bold
text-xl
">

Priority Prediction

</h2>


</div>



<div className="
mt-5
bg-red-50
rounded-2xl
p-5
">


<p className="
text-sm
text-gray-500
">

AI Predicted Priority

</p>


<p className="
text-3xl
font-bold
text-red-600
mt-2
">

{priority}

</p>


</div>


</div>


);


}


export default PriorityCard;