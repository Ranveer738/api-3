import requests
from datetime import datetime 

def start_tech():
    base_url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"
    api_key = "YOUR_API_NINJAS_KEY"
    headers = {"X-Api-Key": api_key}
    
    viewed_history = []
    
    print("==================================")
    print("Multi-Category Fact Retrieval")
    print("Categories: computers, food, history, space, sports")
    print("Command: [Enter]=Random [Category Name]=Fetch Category [h]=History [s]=Save [q]=Exit")
    
    while True:
        cm = input("\nEnter Command or Category: ").strip().lower()

        if cm == 'q':
            print("Closing Terminal.Goodbye!")
            break
        elif cm == 'h':
            print("\n -- Session History--")
            if not viewed_history:
                print("No facts in history yet")
            else:
                for idx, item in enumerate(viewed_history):
                    print(f"[{idx+1}] {item}")
                    print("-"*23)
        elif cm == 's':
            if not viewed_history:
                print("History is empty.nothing to save")
            else:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open("Categorized_facts.txt", "a", encoding="utf-8") as file:
                    file.write(f"=== Session Archive: {timestamp} ==\n")
                    for item in viewed_history:
                        file.write(f"- {item}\n")
                print("History Saved")
        else:
            try:
                params = {}
                if cm in ["computers", "food", "history", "space", "sports"]:
                    params["category"] = cm
                
                response = requests.get(base_url, headers=headers, params=params, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    fact_text = data[0]["fact"]
                    print(f"Fact---> {fact_text}")
                    
                    if fact_text not in viewed_history:
                        viewed_history.append(fact_text)
                else:
                    print("Failed. Status code error.")
            except Exception:
                print("Connection timeout or error")

if __name__ == "__main__":
    start_tech()