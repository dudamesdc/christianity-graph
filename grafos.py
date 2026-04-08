import os,json,spacy,re
from rules_ner import patterns 


start_pattern = re.escape("Go to theChronological Listof all Early Christian Writings")
end_pattern = re.escape(".html>.")

pattern = re.compile(f"{start_pattern}.*?{end_pattern}", re.DOTALL)

DATA_DIRECTORY = "data"
OUTPUT_GRAPH_FILE = "graph_edges.json"
def clean_text(text):

    return pattern.sub("", text)

def configure_pipeline():
    print("Loading spaCy model...")
    # Load the English base model
    nlp = spacy.load("en_core_web_sm")
    nlp.max_length = 2000000
    # Add EntityRuler BEFORE the standard NER model
    ruler = nlp.add_pipe("entity_ruler", before="ner")
    ruler.add_patterns(patterns)
    
    return nlp

def process_text_in_blocks(text, nlp, block_size=500000):
    """
    Splits the text into slices of 500,000 characters (approx. half the standard limit).
    """
    entities_in_file = set()
    
    # Iterate through the text jumping by block_size
    for i in range(0, len(text), block_size):
        # Extract the slice (string slicing in Python is O(k))
        text_slice = text[i : i + block_size]
        
        # Process the slice with the model
        doc = nlp(text_slice)
        
        # Collect entities
        for ent in doc.ents:
            if ent.label_.startswith("NODE_"):
                entities_in_file.add(ent.label_)
                
    return entities_in_file
def extract_edges(nlp):
    edges_found = []
    
    # Iterate through all folders inside "data/"
    if not os.path.exists(DATA_DIRECTORY):
        print(f"Error: Directory '{DATA_DIRECTORY}' does not exist.")
        return []

    print("Starting entity extraction in texts...")

    for folder_name in os.listdir(DATA_DIRECTORY):
        folder_path = os.path.join(DATA_DIRECTORY, folder_name)
        
        # Ignore loose files, only enter document folders
        if os.path.isdir(folder_path):
            
            # The source document ID is the formatted folder name itself
            source_node = f"NODE_DOC:{folder_name.replace(' ', '_')}"
            print(f"Analyzing texts from: {folder_name}")
            
            for file_name in os.listdir(folder_path):
                if file_name.endswith(".txt"):
                    file_path = os.path.join(folder_path, file_name)
                    
                    with open(file_path, "r", encoding="utf-8") as f:
                        raw_text = f.read()
                        text = clean_text(raw_text)

                        
                    entities_in_this_text = process_text_in_blocks(text, nlp)
                            
                    # Convert Set into edges for JSON
                    for target_label in entities_in_this_text:
                        node_type, target_id = target_label.split(":", 1)
                        
                        edges_found.append({
                            "source": source_node,
                            "target": target_label,
                            "relation": "CITES" if node_type == "NODE_DOC" else "MENTIONS"
                        })
                        
    return edges_found

if __name__ == "__main__":
    nlp_model = configure_pipeline()
    list_of_edges = extract_edges(nlp_model)
    
    # Save the result
    with open(OUTPUT_GRAPH_FILE, "w", encoding="utf-8") as f:
        json.dump(list_of_edges, f, ensure_ascii=False, indent=4)
        
    print(f"\nExtraction complete! {len(list_of_edges)} edges saved in {OUTPUT_GRAPH_FILE}.")