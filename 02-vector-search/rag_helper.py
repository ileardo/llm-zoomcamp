from minsearch import Index
from typing import Any

INSTRUCTIONS = """
Your task is to answer questions from the course participants
based on the provided context.

Use the context to find relevant information and provide accurate
answers. If the answer is not found in the context,
respond with "I don't know."
"""

PROMPT_TEMPLATE = """
QUESTION: {question}

CONTEXT:
{context}
""".strip()

class RAGBase:
    
    def __init__(
        self,
        index: Index,
        llm_client: Any,
        instructions: str = INSTRUCTIONS,
        prompt_template: str = PROMPT_TEMPLATE,
        course: str = 'llm-zoomcamp',
        model: str = 'gpt-5.4-mini',
    ):
        self.index = index
        self.llm_client = llm_client
        self.instructions = instructions
        self.prompt_template = prompt_template
        self.course = course
        self.model = model
        
    def search(self, query: str, num_results: int = 5) -> list[dict]:
        """
        Search for relevant documents based on the query.

        Args:
            query (str): The search query.
            num_results (int): The number of results to return.

        Returns:
            list: A list of dictionaries containing the search results.
        """
        boost_dict = {"question": 2.0, "section": 0.5}
        filter_dict = {"course": self.course}

        return self.index.search(
            query,
            boost_dict=boost_dict,
            filter_dict=filter_dict,
            num_results=num_results
        )
        
    @staticmethod
    def build_context(search_results: list[dict]) -> str:
        """
        Build a context string from the search results.

        Args:
            search_results (list): A list of dictionaries containing the search results.

        Returns:
            str: The context string.
        """
        lines = []

        for doc in search_results:
            lines.append(doc["section"])
            lines.append("Q: " + doc["question"])
            lines.append("A: " + doc["answer"])
            lines.append("")

        return "\n".join(lines).strip()
    
    def build_prompt(self, query: str, search_results: list[dict]) -> str:
        """
        Build a prompt for the LLM based on the query and search results.
        
        Args:
            query (str): The search query.
            search_results (list): A list of dictionaries containing the search results.

        Returns:
            str: The prompt string.
        """ 
        
        context = self.build_context(search_results)
        prompt = self.prompt_template.format(question=query, context=context)
        
        return prompt
    
    def llm(self, user_prompt: str) -> str:
        """
        Generate a response from the LLM based on the user prompt.
        
        Args:
            user_prompt (str): The user prompt.
            
        Returns:
            str: The response from the LLM.
        """
        
        input_messages = [
            {"role": "developer", "content": self.instructions},
            {"role": "user", "content": user_prompt}
        ]

        response = self.llm_client.responses.create(
            model=self.model,
            input=input_messages
        )

        return response.output_text
    
    def rag_query(self, query: str) -> str:
        """
        Perform a RAG (Retrieval-Augmented Generation) operation based on the query.

        Args:
            query (str): The search query.

        Returns:
            str: The generated response.
        """
        
        search_results = self.search(query)
        prompt = self.build_prompt(query, search_results)
        response = self.llm(prompt)
        
        return response
 

class RAGVector(RAGBase):

    def __init__(self, embedder, **kwargs):
        super().__init__(**kwargs)
        self.embedder = embedder

    def search(self, query, num_results=5):
        query_vector = self.embedder.encode(query)
        filter_dict = {"course": self.course}

        return self.index.search(
            query_vector,
            num_results=num_results,
            filter_dict=filter_dict
        )