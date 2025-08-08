import marimo

__generated_with = "0.14.10"
app = marimo.App(layout_file="layouts/agent-eval.slides.json")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""# How to Evaluate an AI-Agent 🤖🕴""")
    return


@app.cell
def _(mo):
    agent_img = mo.image(src="./images/ai-agent-thay-doi-cach-tuong-tac-tren-internet-nhu-the-nao-1741761758.webp")

    mo.md(
        f"""
        <H1 style="text-align: center;">
        What is an AI-agent?
        </H1>
        {agent_img}
    """
    )
    return


@app.cell
def _(mo):
    superai_img = mo.image(src="./images/superai.png", width="1000px")
    minh_img = mo.image(src="./images/minh.jpeg", width=200, height=200)
    onyx_img = mo.image(src="./images/onyx.webp", width=200, height=200)
    hieu_img = mo.image(src="./images/hieu.jpeg", width=200, height=200)
    evan_img = mo.image(src="./images/evan.jpeg")

    # Create left vertical stack of 3 people
    left_column = mo.vstack([onyx_img, minh_img, hieu_img], gap="1em")

    # Stack left column next to superai image
    centre=mo.hstack(
        [left_column, superai_img],
        widths=[0.2, 1],  # left fits content, right stretches
        align="center",
        gap="2em"
    )
    top_text = mo.md(f"""
        <h1 style="text-align: center;">
            Why does Pixta need AI Agents?
        </h1>
    """)
    mo.vstack([top_text, centre, evan_img], gap="7")
    return


@app.cell
def _(mo):
    central_issue = mo.md("#Evaluating an AI Agent is HARD:")

    ambiguity = mo.md(
    f"""
    <H2>
        Ambiguous
    </H2>
    <div>
        <strong>No ground truth:</strong> Many AI agents generate open-ended outputs (e.g. summaries, plans, or decisions) with no clear "right answer".
    </div>
    <div>
        <strong>Subjective evaluation:</strong> Judging whether the agent did a “good” job often requires human judgment. 
    </div>
    <div>
    <strong>Task ambiguity: </strong> Prompts or tasks may be vague, making it unclear what qualifies as success or failure.
    </div>""")

    metric_design = mo.md(
    f"""
    <H2>
        Metric Design
    </H2>
    <div>
        <strong>Standard metrics fall short:</strong> 
    BLEU/ROUGE (used in NLP) don’t capture quality in agent behavior.
    </div>
    <div>
        <strong>Emergent behavior is hard to score: </strong> Agents may solve tasks creatively or with unexpected methods
    </div>
    <div>
        <strong>Reward hacking:</strong> Agents might game your metric without doing useful work (e.g., shortcutting task chains, hallucinating correct-looking answers).
    </div>"""
    )

    evaluating_reasoning = mo.md(
        f"""
    <H2>
        Evaluating Reasoning
    </H2>
    <div>
        <strong>Hard to trace chain-of-thought:</strong> 
    LLM agents often take many intermediate steps — evaluating each one is costly and complex.
    </div>
    <div>
        <strong>Lack of interpretability:</strong> It’s hard to know why an agent succeeded or failed at a task.
    </div>
    <div>
        <strong>Planning failure modes:</strong>  Agents might hallucinate tools, invent subgoals, or derail without clear signals in your metrics.
    </div>"""
    )

    mo.vstack([
        central_issue, mo.hstack([ambiguity, metric_design, evaluating_reasoning], gap=1.0)
    ], gap=5.0)
    return


@app.cell
def _(mo):
    langchain_ragas = mo.md("#Fret not because LangSmith ⛓️‍💥🥳")
    langsmith_img = mo.image(src="./images/langsmith-color.png", height=700, width=700)

    mo.vstack(
        [langchain_ragas, langsmith_img], gap=0, align='center'
    )

    return


@app.cell
def _(mo):
    mo.image(src="./images/architecture.png")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""## Build the agent""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### Install dependencies""")
    return


@app.cell
def _():
    # magic command not supported in marimo; please file an issue to add support
    # %%capture --no-stderr
    # %pip install --upgrade --quiet langgraph langchain_openai openai langchain_community langchain_core SQLAlchemy python-dotenv typing-extensions pydantic scikit-learn asttokens tabulate langsmith
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### Load env variables""")
    return


@app.cell
def _(os):
    from dotenv import load_dotenv

    load_dotenv('/home/darren/langchain_seminar/.env')
    # Environment variables loaded successfully
    return


@app.cell
def _():
    import os
    return (os,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### Download database""")
    return


@app.cell
def _():
    import requests

    url = "https://storage.googleapis.com/benchmarks-artifacts/chinook/Chinook.db"

    response = requests.get(url)

    if response.status_code == 200:
        # Open a local file in binary write mode
        with open("chinook.db", "wb") as file:
            # Write the content of the response (the file) to the local file
            file.write(response.content)
        print("File downloaded and saved as Chinook.db")
    else:
        print(f"Failed to download the file. Status code: {response.status_code}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### List tables""")
    return


@app.cell
def _():
    from langsmith import traceable
    return (traceable,)


@app.cell
def _():
    import sqlite3
    return (sqlite3,)


@app.cell
def _(sqlite3):
    # Connect to the database
    conn = sqlite3.connect("chinook.db")
    cursor = conn.cursor()

    # Fetch the names of all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    # Print the names of all tables
    print("Tables in the database:")
    for table in tables:
        print(table[0])

    # Close the connection
    conn.close()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r""" """)
    return


@app.cell(hide_code=True)
def _(mo):
    refund_subgraph=mo.md("##Define refund subgraph")
    refund_subgraph_img=mo.image(src="./images/refund.png", width="200px")

    mo.vstack([refund_subgraph, refund_subgraph_img], )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Helper functions to fetch invoice info and execute refunds""")
    return


@app.cell
def _(sqlite3, traceable):
    @traceable
    def refund_helper(invoice_id: int | None, invoice_line_ids: list[int] | None, mock: bool=False) -> float:
        """Given an Invoice ID and/or Invoice Line IDs, delete the relevant Invoice/InvoiceLine records in the Chinook DB.

        Args:
            invoice_id: The Invoice to delete.
            invoice_line_ids: The Invoice Lines to delete.
            mock: If True, do not actually delete the specified Invoice/Invoice Lines. Used for testing purposes.

        Returns:
            float: The total dollar amount that was deleted (or mock deleted).
        """
        if invoice_id is None and invoice_line_ids is None:
            return 0.0
        conn = sqlite3.connect('chinook.db')
        cursor = conn.cursor()
        total_refund = 0.0
        try:
            if invoice_id is not None:
                cursor.execute('\n                SELECT Total\n                FROM Invoice\n                WHERE InvoiceId = ?\n            ', (invoice_id,))
                result = cursor.fetchone()
                if result:
                    total_refund = total_refund + result[0]
                if not mock:
                    cursor.execute('\n                    DELETE FROM InvoiceLine\n                    WHERE InvoiceId = ?\n                ', (invoice_id,))
                    cursor.execute('\n                    DELETE FROM Invoice\n                    WHERE InvoiceId = ?\n                ', (invoice_id,))
            if invoice_line_ids is not None:
                placeholders = ','.join(['?' for _ in invoice_line_ids])
                cursor.execute(f'\n                SELECT SUM(UnitPrice * Quantity)\n                FROM InvoiceLine\n                WHERE InvoiceLineId IN ({placeholders})\n            ', invoice_line_ids)
                result = cursor.fetchone()
                if result and result[0]:
                    total_refund = total_refund + result[0]
                if not mock:
                    cursor.execute(f'\n                    DELETE FROM InvoiceLine\n                    WHERE InvoiceLineId IN ({placeholders})\n                ', invoice_line_ids)
            conn.commit()
        except sqlite3.Error as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
        return float(total_refund)
    return (refund_helper,)


@app.cell
def _(sqlite3, traceable):
    @traceable
    def lookup_helper(customer_first_name: str, customer_last_name: str, customer_phone: str, track_name: str | None, album_title: str | None, artist_name: str | None, purchase_date_iso_8601: str | None) -> list[dict]:
        """Find all of the Invoice Line IDs in the Chinook DB for the given filters.

        Returns:
            a list of dictionaries that contain keys: {
                'invoice_line_id',
                'track_name',
                'artist_name',
                'purchase_date',
                'quantity_purchased',
                'price_per_unit'
            }
        """
        conn = sqlite3.connect('chinook.db')
        cursor = conn.cursor()
        query = '\n    SELECT\n        il.InvoiceLineId,\n        t.Name as track_name,\n        art.Name as artist_name,\n        i.InvoiceDate as purchase_date,\n        il.Quantity as quantity_purchased,\n        il.UnitPrice as price_per_unit\n    FROM InvoiceLine il\n    JOIN Invoice i ON il.InvoiceId = i.InvoiceId\n    JOIN Customer c ON i.CustomerId = c.CustomerId\n    JOIN Track t ON il.TrackId = t.TrackId\n    JOIN Album alb ON t.AlbumId = alb.AlbumId\n    JOIN Artist art ON alb.ArtistId = art.ArtistId\n    WHERE c.FirstName = ?\n    AND c.LastName = ?\n    AND c.Phone = ?\n    '
        params = [customer_first_name, customer_last_name, customer_phone]
        if track_name:
            query = query + ' AND t.Name = ?'
            params.append(track_name)
        if album_title:
            query = query + ' AND alb.Title = ?'
            params.append(album_title)
        if artist_name:
            query = query + ' AND art.Name = ?'
            params.append(artist_name)
        if purchase_date_iso_8601:
            query = query + ' AND date(i.InvoiceDate) = date(?)'
            params.append(purchase_date_iso_8601)
        cursor.execute(query, params)
        results = cursor.fetchall()
        output = []
        for row in results:
            output.append({'invoice_line_id': row[0], 'track_name': row[1], 'artist_name': row[2], 'purchase_date': row[3], 'quantity_purchased': row[4], 'price_per_unit': row[5]})
        conn.close()
        return output
    return (lookup_helper,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Build the graph""")
    return


@app.cell
def _():
    from typing_extensions import Annotated, TypedDict
    return Annotated, TypedDict


@app.cell
def _(Annotated, TypedDict, lookup_helper, refund_helper, traceable):
    from typing import Literal
    import json
    from langchain.chat_models import init_chat_model
    from langchain_core.runnables import RunnableConfig
    from langgraph.graph import END, StateGraph
    from langgraph.graph.message import AnyMessage, add_messages
    from langgraph.types import Command
    from tabulate import tabulate

    class State(TypedDict):
        """Agent state."""
        messages: Annotated[list[AnyMessage], add_messages]
        followup: str | None
        route_to: str | None
        invoice_id: int | None
        invoice_line_ids: list[int] | None
        customer_first_name: str | None
        customer_last_name: str | None
        customer_phone: str | None
        track_name: str | None
        album_title: str | None
        artist_name: str | None
        purchase_date_iso_8601: str | None
    gather_info_instructions = "You are managing an online music store that sells song tracks. Customers can buy multiple tracks at a time and these purchases are recorded in a database as an Invoice per purchase and an associated set of Invoice Lines for each purchased track.\n\nYour task is to help customers who would like a refund for one or more of the tracks they've purchased. In order for you to be able refund them, the customer must specify the Invoice ID to get a refund on all the tracks they bought in a single transaction, or one or more Invoice Line IDs if they would like refunds on individual tracks.\n\nOften a user will not know the specific Invoice ID(s) or Invoice Line ID(s) for which they would like a refund. In this case you can help them look up their invoices by asking them to specify:\n- Required: Their first name, last name, and phone number.\n- Optionally: The track name, artist name, album name, or purchase date.\n\nIf the customer has not specified the required information (either Invoice/Invoice Line IDs or first name, last name, phone) then please ask them to specify it."

    class PurchaseInformation(TypedDict):
        """All of the known information about the invoice / invoice lines the customer would like refunded. Do not make up values, leave fields as null if you don't know their value."""
        invoice_id: int | None
        invoice_line_ids: list[int] | None
        customer_first_name: str | None
        customer_last_name: str | None
        customer_phone: str | None
        track_name: str | None
        album_title: str | None
        artist_name: str | None
        purchase_date_iso_8601: str | None
        followup: Annotated[str | None, ..., "If the user hasn't enough identifying information, please tell them what the required information is and ask them to specify it."]
    info_llm = init_chat_model('claude-3-5-sonnet-latest').with_structured_output(PurchaseInformation, method='json_schema', include_raw=True)

    @traceable
    async def gather_info(state: State) -> dict:
        info = await info_llm.ainvoke([{'role': 'system', 'content': gather_info_instructions}, *state['messages']])
        parsed = info['parsed']
        # Store routing decision in state
        if any((parsed[k] for k in ('invoice_id', 'invoice_line_ids'))):
            route_to = 'refund'
        elif all((parsed[k] for k in ('customer_first_name', 'customer_last_name', 'customer_phone'))):
            route_to = 'lookup'
        else:
            route_to = '__end__'
        update = {'messages': [info['raw']], 'route_to': route_to, **parsed}
        return update

    @traceable
    def route_after_gather_info(state: State) -> Literal['lookup', 'refund', '__end__']:
        return state.get('route_to', '__end__')

    @traceable
    def refund(state: State, config: RunnableConfig) -> dict:
        mock = config.get('configurable', {}).get('env', 'prod') == 'test'
        refunded = refund_helper(invoice_id=state['invoice_id'], invoice_line_ids=state['invoice_line_ids'], mock=mock)
        response = f'You have been refunded a total of: ${refunded:.2f}. Is there anything else I can help with?'
        return {'messages': [{'role': 'assistant', 'content': response}], 'followup': response}

    @traceable
    def lookup(state: State) -> dict:
        args = (state[k] for k in ('customer_first_name', 'customer_last_name', 'customer_phone', 'track_name', 'album_title', 'artist_name', 'purchase_date_iso_8601'))
        results = lookup_helper(*args)
        if not results:
            response = "We did not find any purchases associated with the information you've provided. Are you sure you've entered all of your information correctly?"
            followup = response
        else:
            response = f'Which of the following purchases would you like to be refunded for?\n\n```json{json.dumps(results, indent=2)}\n```'
            followup = f"Which of the following purchases would you like to be refunded for?\n\n{tabulate(results, headers='keys')}"
        return {'messages': [{'role': 'assistant', 'content': response}], 'followup': followup, 'invoice_line_ids': [res['invoice_line_id'] for res in results]}
    _graph_builder = StateGraph(State)
    _graph_builder.add_node(gather_info)
    _graph_builder.add_node(refund)
    _graph_builder.add_node(lookup)
    _graph_builder.set_entry_point('gather_info')
    _graph_builder.add_conditional_edges(
        'gather_info',
        route_after_gather_info,
        {
            'lookup': 'lookup',
            'refund': 'refund',
            '__end__': END
        }
    )
    _graph_builder.add_edge('lookup', END)
    _graph_builder.add_edge('refund', END)
    refund_graph = _graph_builder.compile()
    return (
        Command,
        END,
        Literal,
        State,
        StateGraph,
        init_chat_model,
        refund_graph,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### Define question answering subgraph""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image(src="./images/lookup.png")
    return


@app.cell
def _(init_chat_model, sqlite3):
    from langchain.embeddings import init_embeddings
    from langchain_core.tools import tool
    from langchain_core.vectorstores import InMemoryVectorStore
    from langgraph.prebuilt import create_react_agent

    def index_fields() -> tuple[InMemoryVectorStore, InMemoryVectorStore, InMemoryVectorStore]:
        """Create an index for all artists, an index for all albums, and an index for all songs."""
        try:
            conn = sqlite3.connect('chinook.db')
            cursor = conn.cursor()
            tracks = cursor.execute('SELECT Name FROM Track').fetchall()
            artists = cursor.execute('SELECT Name FROM Artist').fetchall()
            albums = cursor.execute('SELECT Title FROM Album').fetchall()
        finally:
            if conn:
                conn.close()
        embeddings = init_embeddings('google_vertexai:text-embedding-004')
        track_store = InMemoryVectorStore(embeddings)
        artist_store = InMemoryVectorStore(embeddings)
        album_store = InMemoryVectorStore(embeddings)
        track_store.add_texts([t[0] for t in tracks])
        artist_store.add_texts([a[0] for a in artists])
        album_store.add_texts([a[0] for a in albums])
        return (track_store, artist_store, album_store)
    (track_store, artist_store, album_store) = index_fields()

    @tool
    def lookup_track(track_name: str | None=None, album_title: str | None=None, artist_name: str | None=None) -> list[dict]:
        """Lookup a track in Chinook DB based on identifying information about.

        Returns:
            a list of dictionaries per matching track that contain keys {'track_name', 'artist_name', 'album_name'}
        """
        conn = sqlite3.connect('chinook.db')
        cursor = conn.cursor()
        query = '\n    SELECT DISTINCT t.Name as track_name, ar.Name as artist_name, al.Title as album_name\n    FROM Track t\n    JOIN Album al ON t.AlbumId = al.AlbumId\n    JOIN Artist ar ON al.ArtistId = ar.ArtistId\n    WHERE 1=1\n    '
        params = []
        if track_name:
            track_name = track_store.similarity_search(track_name, k=1)[0].page_content
            query = query + ' AND t.Name LIKE ?'
            params.append(f'%{track_name}%')
        if album_title:
            album_title = album_store.similarity_search(album_title, k=1)[0].page_content
            query = query + ' AND al.Title LIKE ?'
            params.append(f'%{album_title}%')
        if artist_name:
            artist_name = artist_store.similarity_search(artist_name, k=1)[0].page_content
            query = query + ' AND ar.Name LIKE ?'
            params.append(f'%{artist_name}%')
        cursor.execute(query, params)
        results = cursor.fetchall()
        tracks = [{'track_name': row[0], 'artist_name': row[1], 'album_name': row[2]} for row in results]
        conn.close()
        return tracks

    @tool
    def lookup_album(track_name: str | None=None, album_title: str | None=None, artist_name: str | None=None) -> list[dict]:
        """Lookup an album in Chinook DB based on identifying information about.

        Returns:
            a list of dictionaries per matching album that contain keys {'album_name', 'artist_name'}
        """
        conn = sqlite3.connect('chinook.db')
        cursor = conn.cursor()
        query = '\n    SELECT DISTINCT al.Title as album_name, ar.Name as artist_name\n    FROM Album al\n    JOIN Artist ar ON al.ArtistId = ar.ArtistId\n    LEFT JOIN Track t ON t.AlbumId = al.AlbumId\n    WHERE 1=1\n    '
        params = []
        if track_name:
            query = query + ' AND t.Name LIKE ?'
            params.append(f'%{track_name}%')
        if album_title:
            query = query + ' AND al.Title LIKE ?'
            params.append(f'%{album_title}%')
        if artist_name:
            query = query + ' AND ar.Name LIKE ?'
            params.append(f'%{artist_name}%')
        cursor.execute(query, params)
        results = cursor.fetchall()
        albums = [{'album_name': row[0], 'artist_name': row[1]} for row in results]
        conn.close()
        return albums

    @tool
    def lookup_artist(track_name: str | None=None, album_title: str | None=None, artist_name: str | None=None) -> list[str]:
        """Lookup an album in Chinook DB based on identifying information about.

        Returns:
            a list of matching artist names
        """
        conn = sqlite3.connect('chinook.db')
        cursor = conn.cursor()
        query = '\n    SELECT DISTINCT ar.Name as artist_name\n    FROM Artist ar\n    LEFT JOIN Album al ON al.ArtistId = ar.ArtistId\n    LEFT JOIN Track t ON t.AlbumId = al.AlbumId\n    WHERE 1=1\n    '
        params = []
        if track_name:
            query = query + ' AND t.Name LIKE ?'
            params.append(f'%{track_name}%')
        if album_title:
            query = query + ' AND al.Title LIKE ?'
            params.append(f'%{album_title}%')
        if artist_name:
            query = query + ' AND ar.Name LIKE ?'
            params.append(f'%{artist_name}%')
        cursor.execute(query, params)
        results = cursor.fetchall()
        artists = [row[0] for row in results]
        conn.close()
        return artists
    qa_llm = init_chat_model('claude-3-5-sonnet-latest')
    qa_graph = create_react_agent(qa_llm, [lookup_track, lookup_artist, lookup_album])
    return (qa_graph,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### Define supervisor node""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image(src="./images/with-supervisor.png")
    return


@app.cell
async def _(
    Command,
    END,
    Literal,
    State,
    StateGraph,
    TypedDict,
    init_chat_model,
    qa_graph,
    refund_graph,
    traceable,
):
    class UserIntent(TypedDict):
        """The user's current intent in the conversation"""
        intent: Literal['refund', 'question_answering']
    router_llm = init_chat_model('anthropic:claude-3-5-sonnet-latest').with_structured_output(UserIntent, method='json_schema', strict=True)
    route_instructions = "You are managing an online music store that sells song tracks. You can help customers in two types of ways: (1) answering general questions about tracks sold at your store, (2) helping them get a refund on a purhcase they made at your store.\n\nBased on the following conversation, determine if the user is currently seeking general information about song tracks or if they are trying to refund a specific purchase.\n\nReturn 'refund' if they are trying to get a refund and 'question_answering' if they are asking a general music question. Do NOT return anything else. Do NOT try to respond to the user.\n"

    @traceable
    async def intent_classifier(state: State) -> Command[Literal['refund_agent', 'question_answering_agent']]:

        response = router_llm.invoke([{'role': 'system', 'content': route_instructions}, *state['messages']])
        return Command(goto=response['intent'] + '_agent')

    @traceable
    def compile_followup(state: State) -> dict:
        """Set the followup to be the last message if it hasn't explicitly been set."""
        if not state.get('followup'):
            return {'followup': state['messages'][-1].content}
        return {}
    _graph_builder = StateGraph(State)
    _graph_builder.add_node(intent_classifier)
    _graph_builder.add_node('refund_agent', refund_graph)
    _graph_builder.add_node('question_answering_agent', qa_graph)
    _graph_builder.add_node(compile_followup)
    _graph_builder.set_entry_point('intent_classifier')
    _graph_builder.add_edge('refund_agent', 'compile_followup')
    _graph_builder.add_edge('question_answering_agent', 'compile_followup')
    _graph_builder.add_edge('compile_followup', END)
    graph = _graph_builder.compile()
    state = await graph.ainvoke({'messages': [{'role': 'user', 'content': "my name is Aaron Mitchell and my number is +1 (204) 452-6452. I bought some songs by Led Zeppelin that i'd like refunded"}]})
    print(state['followup'])
    return (graph,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""## Evaluate the agent""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image(src="./images/evals-conceptual.png")
    return


@app.cell
def _(mo):
    mo.md(r"""### 1. Final Response Evaluator""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image(src="./images/final-response.png")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Create a dataset""")
    return


@app.cell
def _():
    from langsmith import Client
    client = Client()
    _examples = [{'question': 'How many songs do you have by James Brown', 
                  'response': 'We have 20 songs by James Brown'}, 
                 {'question': "My name is Aaron Mitchell and I'd like a refund.", 
                  'response': "I need some more information to help you with the refund. Please specify your phone number, the invoice ID, or the line item IDs for the purchase you'd like refunded."}, 
                 {'question': "My name is Aaron Mitchell and I'd like a refund on my Led Zeppelin purchases. My number is +1 (204) 452-6452", 
                  'response': 'Which of the following purchases would you like to be refunded for?\n\n  invoice_line_id  track_name                        artist_name    purchase_date          quantity_purchased    price_per_unit\n-----------------  --------------------------------  -------------  -------------------  --------------------  ----------------\n              267  How Many More Times               Led Zeppelin   2009-08-06 00:00:00                     1              0.99\n              268  What Is And What Should Never Be  Led Zeppelin   2009-08-06 00:00:00                     1              0.99'}, 
                 {'question': 'Who recorded Wish You Were Here again?', 
                  'response': 'Wish You Were Here is an album by Pink Floyd'}, 
                 {'question': 'I want a full refund for invoice 237', 
                  'response': 'You have been refunded $0.99.'}]
    dataset_name = 'Chinook Customer Service Bot: Final Response'
    if not client.has_dataset(dataset_name=dataset_name):
        _dataset = client.create_dataset(dataset_name=dataset_name)
        client.create_examples(inputs=[{'question': ex['question']} for ex in _examples], outputs=[{'response': ex['response']} for ex in _examples], dataset_id=_dataset.id)
    return Client, dataset_name


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Define application logic to be evaluated""")
    return


@app.cell
def _(graph):
    # Target function
    async def run_graph(inputs: dict) -> dict:
        """Run graph and track the final response."""
        result = await graph.ainvoke({"messages": [
            { "role": "user", "content": inputs['question']},
        ]}, config={"env": "test"})
        return {"response": result["followup"]}
    return (run_graph,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Define evaluator""")
    return


@app.cell
def _(Annotated, TypedDict, init_chat_model, traceable):
    # LLM-as-judge instructions
    grader_instructions = """You are a teacher grading a quiz.

    You will be given a QUESTION, the GROUND TRUTH (correct) RESPONSE, and the STUDENT RESPONSE.

    Here is the grade criteria to follow:
    (1) Grade the student responses based ONLY on their factual accuracy relative to the ground truth answer.
    (2) Ensure that the student response does not contain any conflicting statements.
    (3) It is OK if the student response contains more information than the ground truth response, as long as it is factually accurate relative to the  ground truth response.

    Correctness:
    True means that the student's response meets all of the criteria.
    False means that the student's response does not meet all of the criteria.

    Explain your reasoning in a step-by-step manner to ensure your reasoning and conclusion are correct."""

    # LLM-as-judge output schema
    class Grade(TypedDict):
        """Compare the expected and actual answers and grade the actual answer."""
        reasoning: Annotated[str, ..., "Explain your reasoning for whether the actual response is correct or not."]
        is_correct: Annotated[bool, ..., "True if the student response is mostly or exactly correct, otherwise False."]

    # Judge LLM
    grader_llm = init_chat_model("claude-3-5-sonnet-latest", temperature=0).with_structured_output(Grade, method="json_schema", strict=True)

    # Evaluator function
    @traceable
    async def final_answer_correct(inputs: dict, outputs: dict, reference_outputs: dict) -> bool:
        """Evaluate if the final response is equivalent to reference response."""
        # Note that we assume the outputs has a 'response' dictionary. We'll need to make sure
        # that the target function we define includes this key.
        user = f"""QUESTION: {inputs['question']}
        GROUND TRUTH RESPONSE: {reference_outputs['response']}
        STUDENT RESPONSE: {outputs['response']}"""

        grade = await grader_llm.ainvoke([{"role": "system", "content": grader_instructions}, {"role": "user", "content": user}])
        return grade["is_correct"]
    return (final_answer_correct,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Run evaluation""")
    return


@app.cell
async def _(Client, dataset_name, final_answer_correct, run_graph):
    client_1 = Client()
    _experiment_results = await client_1.aevaluate(run_graph, data=dataset_name, evaluators=[final_answer_correct], experiment_prefix='sql-agent-gpt4o-e2e', num_repetitions=1, max_concurrency=4)
    _experiment_results.to_pandas()
    return (client_1,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### 2. Single Step Evaluator""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image(src="./images/single-step.png")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Create dataset""")
    return


@app.cell
def _(client_1):
    _examples = [{'messages': [{'role': 'user', 'content': 'i bought some tracks recently and i dont like them'}], 
                  'route': 'refund_agent'}, 
                 {'messages': [{'role': 'user', 'content': 'I was thinking of purchasing some Rolling Stones tunes, any recommendations?'}], 
                  'route': 'question_answering_agent'}, 
                 {'messages': [{'role': 'user', 'content': 'i want a refund on purchase 237'}, 
                               {'role': 'assistant', 'content': "I've refunded you a total of $1.98. How else can I help you today?"}, 
                               {'role': 'user', 'content': 'did prince release any albums in 2000?'}], 
                  'route': 'question_answering_agent'}, 
                 {'messages': [{'role': 'user', 'content': "i purchased a cover of Yesterday recently but can't remember who it was by, which versions of it do you have?"}], 
                  'route': 'question_answering_agent'}, 
                 {'messages': [{'role': 'user', 'content': 'Can I get my money back? I bought an album from the store last week, but it was the wrong one.'}], 
                  'route': 'refund_agent'}]

    dataset_name_1 = 'Chinook Customer Service Bot: Single Step'

    if not client_1.has_dataset(dataset_name=dataset_name_1):
        _dataset = client_1.create_dataset(dataset_name=dataset_name_1)
        client_1.create_examples(inputs=[{'messages': ex['messages']} for ex in _examples], outputs=[{'route': ex['route']} for ex in _examples], dataset_id=_dataset.id)
    return (dataset_name_1,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Define application logic to be evaluated""")
    return


@app.cell
def _(graph):
    # Target function for running the relevant step
    async def run_intent_classifier(inputs: dict) -> dict:
        # Note that we can access and run the intent_classifier node of our graph directly.
        command = await graph.nodes['intent_classifier'].ainvoke(inputs)
        return {"route": command.goto}
    return (run_intent_classifier,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Define evaluator""")
    return


@app.function
# Evaluator
def correct(outputs: dict, reference_outputs: dict) -> bool:
    """Check if the agent chose the correct route."""
    return outputs["route"] == reference_outputs["route"]


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Run evaluation""")
    return


@app.cell
async def _(client_1, dataset_name_1, run_intent_classifier):
    _experiment_results = await client_1.aevaluate(run_intent_classifier, data=dataset_name_1, evaluators=[correct], experiment_prefix='sql-agent-gpt4o-intent-classifier', max_concurrency=4)
    _experiment_results.to_pandas()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""### 3. Trajectory evaluator""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image(src="./images/trajectory.png")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Create dataset""")
    return


@app.cell
def _(Client):
    client_2 = Client()
    _examples = [{'question': 'How many songs do you have by James Brown', 
                  'response': 'We have 20 songs by James Brown'}, 
                 {'question': "My name is Aaron Mitchell and I'd like a refund.", 
                  'response': "I need some more information to help you with the refund. Please specify your phone number, the invoice ID, or the line item IDs for the purchase you'd like refunded."}, 
                 {'question': "My name is Aaron Mitchell and I'd like a refund on my Led Zeppelin purchases. My number is +1 (204) 452-6452", 
                  'response': 'Which of the following purchases would you like to be refunded for?\n\n  invoice_line_id  track_name                        artist_name    purchase_date          quantity_purchased    price_per_unit\n-----------------  --------------------------------  -------------  -------------------  --------------------  ----------------\n              267  How Many More Times               Led Zeppelin   2009-08-06 00:00:00                     1              0.99\n              268  What Is And What Should Never Be  Led Zeppelin   2009-08-06 00:00:00                     1              0.99'}, 
                 {'question': 'Who recorded Wish You Were Here again?', 
                  'response': 'Wish You Were Here is an album by Pink Floyd'}, 
                 {'question': 'I want a full refund for invoice 237', 
                  'response': 'You have been refunded $0.99.'}]

    dataset_name_2 = 'Chinook Customer Service Bot: Final Response'
    if not client_2.has_dataset(dataset_name=dataset_name_2):
        _dataset = client_2.create_dataset(dataset_name=dataset_name_2)
        client_2.create_examples(inputs=[{'question': ex['question']} for ex in _examples], outputs=[{'response': ex['response']} for ex in _examples], dataset_id=_dataset.id)
        print(f"Dataset '{dataset_name_2}' created successfully!")
    else:
        print(f"Dataset '{dataset_name_2}' already exists.")
    return


@app.cell
def _(Client):
    client_3 = Client()
    _examples = [{'question': 'How many songs do you have by James Brown', 
                  'trajectory': ['intent_classifier', 'question_answering_agent', 'agent', 'tools', 'lookup_track', 'agent', 'compile_followup']}, 
                 {'question': "My name is Aaron Mitchell and I'd like a refund.", 
                  'trajectory': ['intent_classifier', 'refund_agent', 'gather_info', 'compile_followup']}, 
                 {'question': "My name is Aaron Mitchell and I'd like a refund on my Led Zeppelin purchases. My number is +1 (204) 452-6452", 
                  'trajectory': ['intent_classifier', 'refund_agent', 'gather_info', 'lookup', 'compile_followup']}, 
                 {'question': 'Who recorded Wish You Were Here again? What other albums by them do you have?', 
                  'trajectory': ['intent_classifier', 'question_answering_agent', 'agent', 'tools', 'lookup_track', 'agent', 'tools', 'lookup_album', 'agent', 'compile_followup']}, 
                 {'question': 'My name is Aaron Mitchell. My number is +1 (204) 452-6452 and I want a full refund for invoice id 237', 
                  'trajectory': ['intent_classifier', 'refund_agent', 'gather_info', 'refund', 'compile_followup']}]

    dataset_name_3 = 'Chinook Customer Service Bot: Trajectory'
    if not client_3.has_dataset(dataset_name=dataset_name_3):
        _dataset = client_3.create_dataset(dataset_name=dataset_name_3)
        client_3.create_examples(inputs=[{'question': ex['question']} for ex in _examples], outputs=[{'trajectory': ex['trajectory']} for ex in _examples], dataset_id=_dataset.id)
    return client_3, dataset_name_3


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Define application logic to be evaluated""")
    return


@app.cell
def _(graph):

    async def run_graph_1(inputs: dict) -> dict:
        """Run graph and track the trajectory it takes along with the final response."""
        trajectory = []
        async for chunk in graph.astream({'messages': [{'role': 'user', 'content': inputs['question']}]}, subgraphs=True, stream_mode='debug'):
            if chunk[1]['type'] == 'task':
                trajectory.append(chunk[1]['payload']['name'])
                if chunk[1]['payload']['name'] == 'tools' and chunk[1]['type'] == 'task':
                    # Handle the case where messages might be a dict or list
                    try:
                        payload_input = chunk[1]['payload']['input']
                        if 'messages' in payload_input:
                            messages = payload_input['messages']
                            # Check if messages is a list or dict
                            if isinstance(messages, list) and len(messages) > 0:
                                last_message = messages[-1]
                            elif isinstance(messages, dict):
                                # If it's a dict, try to get the last message by finding the highest key
                                message_keys = list(messages.keys())
                                if message_keys:
                                    last_message = messages[message_keys[-1]]
                                else:
                                    continue
                            else:
                                continue

                            # Check if the last message has tool_calls
                            if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
                                for tc in last_message.tool_calls:
                                    trajectory.append(tc['name'])
                    except (KeyError, IndexError, AttributeError, TypeError):
                        # Skip if we can't access the tool calls properly
                        continue
        return {'trajectory': trajectory}
    return (run_graph_1,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Define evaluators""")
    return


@app.cell
def _():

    def evaluate_extra_steps(outputs: dict, reference_outputs: dict) -> dict:
        """Evaluate the number of extra steps in the agent's output."""
        extra_steps = len(outputs['trajectory']) - len(reference_outputs['trajectory'])
        return {'key': 'extra_steps', 'score': extra_steps}


    def evaluate_unmatched_steps(outputs: dict, reference_outputs: dict) -> dict:
        """Evaluate the number of unmatched steps in the agent's output."""
        i = j = 0
        unmatched_steps = 0
        while i < len(reference_outputs['trajectory']) and j < len(outputs['trajectory']):
            if reference_outputs['trajectory'][i] == outputs['trajectory'][j]:
                i = i + 1
            else:
                unmatched_steps = unmatched_steps + 1
            j = j + 1
        unmatched_steps = unmatched_steps + (len(outputs['trajectory']) - j)
        return {'key': 'unmatched_steps', 'score': unmatched_steps}
    return evaluate_extra_steps, evaluate_unmatched_steps


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""##### Run evaluation""")
    return


@app.cell
async def _(
    client_3,
    dataset_name_3,
    evaluate_extra_steps,
    evaluate_unmatched_steps,
    run_graph_1,
):
    _experiment_results = await client_3.aevaluate(run_graph_1, data=dataset_name_3, evaluators=[evaluate_extra_steps, evaluate_unmatched_steps], experiment_prefix='sql-agent-gpt4o-trajectory', num_repetitions=1, max_concurrency=4)
    _experiment_results.to_pandas()
    return


@app.cell
def _(mo):
    "https://blog.langchain.com/evaluating-rag-pipelines-with-ragas-langsmith/"
    mo.image(src="./images/image-21.png")
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    <p>
        "Things I probably forgot about: <br/> 1. Prompt Engineering on Playground <br/> 2. Annotation Queue <br/> 3. Seeing train of thought"

    <p>
    """
    )
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
