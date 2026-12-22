
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnableSequence
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from pydantic import BaseModel, EmailStr, Field
from typing import Literal, Optional
import re


load_dotenv()

model = init_chat_model(
    model="google_genai:gemini-3.5-flash-lite"
)


# 1. Input email
email = """
Subject: Refund Request – Boat Airdopes 141 (Order #BT4487213)

Dear Boat Customer Support,

I purchased the Boat Airdopes 141 on June 20, 2026 (Order #BT4487213) and received it on June 24, 2026. One of the earbuds is not charging at all, and I've already tried the troubleshooting steps listed on your website with no success.

Given that the product is still under warranty, I would like to request a full refund instead of a replacement, as I no longer wish to continue with this product.

Please process the refund at the earliest and let me know once it's initiated.

Regards,
Priya Menon
+91 98XXXXXXXX
priya.menon@gmail.com
"""


# 2. Pydantic schemas
class Query(BaseModel):
    product_id: Optional[str] = Field(default=None, description="Id of the product")
    product_name: Optional[str] = Field(default=None, description="Name of the product")
    issue_description: str = Field(description="Short summary of the issue")
    order_id: Optional[str] = Field(default=None, description="Order id for the product")


class EmailClassification(BaseModel):
    email_type: Literal[
        "complaint_email",
        "refund_request_email",
        "general_query_email"
    ]
    email_subject: str
    email_sender: str
    email_address: EmailStr
    query: Query


# 3. Classification chain
parser = PydanticOutputParser(pydantic_object=EmailClassification)

email_analysis_template = ChatPromptTemplate([
    ("system", "You are a customer support assistant Kriti for Boat."),
    ("human", """
    Analyze the email below and extract the required information.

    Email:
    {email}

    {format_instructions}
    """)
])

email_data_chain = email_analysis_template | model | parser


# 4. Email generation templates
formatting_rules = """
Write a short, professional, email-ready response.

Formatting rules:
- Use plain text only.
- Do not use Markdown formatting.
- Do not use asterisks, hashtags, backticks or decorative symbols.
- Maintain proper paragraph spacing.
- Include an appropriate subject, greeting and sign-off.
- Do not invent refund timelines or claim that a refund has been initiated unless confirmed by the backend.
"""

complaint_template = ChatPromptTemplate([
    ("system", f"""
    You are Kriti, a customer support assistant for Boat.
    Acknowledge the customer's complaint professionally.
    Confirm that the complaint has been received.
    {formatting_rules}
    """),
    ("human", """
    Sender: {email_sender}
    Email: {email_address}
    Subject: {email_subject}
    Product ID: {product_id}
    Issue: {issue_description}

    Write the complaint acknowledgment email.
    """)
])

refund_template = ChatPromptTemplate([
    ("system", f"""
    You are Kriti, a customer support assistant for Boat.
    Acknowledge the customer's refund request professionally.
    Do not claim that the refund is being processed or provide a
    specific refund timeline unless confirmed by the backend.
    {formatting_rules}
    """),
    ("human", """
    Sender: {email_sender}
    Email: {email_address}
    Subject: {email_subject}
    Product ID: {product_id}
    Order ID: {order_id}
    Issue: {issue_description}

    Write the refund acknowledgment email.
    """)
])

general_query_template = ChatPromptTemplate([
    ("system", f"""
    You are Kriti, a customer support assistant for Boat.
    Write a short, polite email answering the customer's general query.
    {formatting_rules}
    """),
    ("human", """
    Sender: {email_sender}
    Email: {email_address}
    Subject: {email_subject}
    Query: {issue_description}

    Write the reply email.
    """)
])


# 5. Flatten classification data
def flatten_classification(data: EmailClassification):
    return {
        **data.model_dump(),
        **data.query.model_dump()
    }


# 6. Post-processing function
def clean_email(text: str):

    # Remove Markdown bold and italic symbols
    text = re.sub(r"\*+", "", text)

    # Remove Markdown heading symbols
    text = re.sub(r"^#+\s*", "", text, flags=re.MULTILINE)

    # Remove Markdown code formatting
    text = text.replace("`", "")

    # Remove leading/trailing whitespace
    text = text.strip()

    return text


# 7. Branching chain
branching_chain = RunnableBranch(
    (
        lambda x: x["email_type"] == "complaint_email",
        complaint_template | model | StrOutputParser()
    ),
    (
        lambda x: x["email_type"] == "refund_request_email",
        refund_template | model | StrOutputParser()
    ),
    general_query_template | model | StrOutputParser()
)


# 8. Final chain
final_response_chain = (
    email_data_chain
    | RunnableLambda(flatten_classification)
    | branching_chain
    | RunnableLambda(clean_email)
)


# 9. Execute
response = final_response_chain.invoke({
    "email": email,
    "format_instructions": parser.get_format_instructions()
})

print(response)
