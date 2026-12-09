import type { ErrorResponse } from "./auth";

const API_URL = import.meta.env.VITE_API_URL;

type AgentRequest={
    query:string
}
type AgentResponse={
    query:string
    response:string
}

export async function agent_chat(data:AgentRequest):Promise<AgentResponse> {
    const response = await fetch(`${API_URL}/chat`,
        {method:"POST",
            headers:{
                "content-type":"application/json"
            },
            body:JSON.stringify(data),
        }
    )
    if (!response.ok){
        const error: ErrorResponse = await response.json()
        if (typeof error.detail === "string"){
            throw new Error(error.detail || "Model error!")
        }else{
            throw new Error(error.detail.map((e)=>e.msg).join("\n"))
        }
    }
    return response.json()
}