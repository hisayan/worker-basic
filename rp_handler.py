import runpod
import time  

async def handler(event):
    print(f"Worker Start")
    yield(f"y:Worker Start\n")

    input = event['input']
    
    prompt = input.get('prompt')  
    seconds = input.get('seconds', 0)  

    print(f"Received prompt: {prompt}")
    print(f"Sleeping for {seconds} seconds...")
    
    yield(f"y:Received prompt: {prompt}\n")
    yield(f"y:Sleeping for {seconds} seconds...\n")

    # Replace the sleep code with your Python function to generate images, text, or run any machine learning workload
    time.sleep(seconds)  

    print(f"Worker End")
    yield(f"y:Worker End\n")    
    return prompt 

if __name__ == '__main__':
    runpod.serverless.start({
        "handler": handler,
        "return_aggregate_stream": True  # ストリーミングレスポンスを有効化
    })
