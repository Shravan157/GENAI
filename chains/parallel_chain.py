# from langchain.chat_models import init_chat_model
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
# from langchain_core.runnables import RunnableParallel
# from pydantic import BaseModel, Field
# from typing import List
# from langchain_groq import ChatGroq

# load_dotenv()


# paragraph = """
# Few inventions in human history have reshaped society as deeply as the movable-type printing press. Before the middle of the fifteenth century, books were rare luxury items. Every single page had to be copied by hand, usually by monks working quietly in monasteries or by professional scribes employed by wealthy rulers. Making just one copy of a long book could take months or even years of painstaking labor. Because books were so expensive and scarce, most ordinary people never held one in their hands, and literacy remained limited to a tiny fraction of the population. When Johannes Gutenberg introduced his mechanical printing press in Mainz, Germany, around 1440, he did not just invent a faster way to make books—he triggered an information revolution that reshaped religion, science, politics, and everyday life across the globe.
# Gutenberg’s genius lay in bringing together several existing ideas into one practical system. While woodblock printing had already been used in East Asia for centuries—including Bi Sheng’s movable ceramic type in eleventh-century China—European languages with smaller alphabets were uniquely suited to metal movable type. Gutenberg developed a durable metal alloy made of lead, tin, and antimony to cast individual letters that could be arranged into words, locked into a wooden frame, coated with thick oil-based ink, and pressed firmly onto paper using a modified screw press similar to those used for making wine or olive oil. Once a page was printed, the metal letters could be separated, cleaned, and reused to print a completely different page. What once took a scribe months to copy could now be produced in hundreds of identical copies within days.
# The impact was immediate and explosive. Within a few decades of Gutenberg’s famous 42-line Bible, printing shops opened in major cities across Europe, from Venice and Paris to London and Krakow. By the year 1500, millions of books had rolled off European presses—more than scribes had produced in the previous thousand years combined. As the supply of books grew, their cost dropped dramatically. Suddenly, merchants, craftsmen, students, and curious townspeople could afford to buy books, pamphlets, and single-sheet broadsides. With reading material finally within reach, literacy rates began to climb steadily across social classes.
# One of the earliest and most dramatic consequences of this print boom was the Protestant Reformation. In 1517, a German monk named Martin Luther wrote his Ninety-Five Theses, questioning certain practices of the Catholic Church. In an earlier era, his criticisms might have remained a local dispute among scholars. Instead, printers quickly translated Luther’s Latin text into German, printed thousands of copies, and distributed them across Europe within weeks. Ordinary people read his arguments directly in their own spoken language rather than relying solely on church officials to interpret Latin scripture for them. Print turned a theological debate into a mass movement that permanently divided Western Christianity and reshaped the political map of Europe.
# Beyond religion, the printing press laid the foundation for the Scientific Revolution. Before print, scientific discoveries were fragile. A scholar might spend a lifetime studying astronomy, anatomy, or mathematics, only for their handwritten notes to be lost in a fire, damaged by dampness, or buried in a private library where few others ever saw them. Even when manuscripts were copied by hand, scribes frequently introduced spelling errors or misread complex diagrams. Printing solved both problems at once. Scientists could now publish exact, identical copies of their observations, star charts, and anatomical drawings for researchers across the continent to read, test, and build upon. Thinkers like Nicolaus Copernicus, Galileo Galilei, and Andreas Vesalius relied on printed books to share data, debate theories, and accelerate human knowledge at a pace never seen before.
# The rise of printing also transformed languages and national identities. During the Middle Ages, Latin was the shared written language of educated Europeans, while everyday people spoke dozens of regional dialects that varied from village to village. To sell as many books as possible, printers began publishing in local vernacular languages such as English, French, German, and Italian. In doing so, they standardized spelling, grammar, and vocabulary. People living hundreds of miles apart began reading the same stories, laws, and news written in the same standardized language, helping to forge stronger shared cultural and national identities.
# At the same time, rulers and authorities quickly realized that printed words could be dangerous to their power. Pamphlets criticizing unfair taxes, corrupt officials, or absolute monarchs could spread rapidly through cities and taverns, sparking public debate and political unrest. Governments responded with censorship laws, licensing rules, and lists of banned books, trying to control what printers could publish. Yet the technology proved nearly impossible to contain. When authorities shut down a press in one city, printers simply moved across a border, printed the banned material, and smuggled it back in. Over time, the spread of printed newspapers and political essays helped nurture modern ideas about free speech, public opinion, and democratic accountability.
# Looking back from the digital age, it is easy to take instant access to information for granted. Today, anyone with a smartphone can read books, news, and scientific articles from around the world in seconds. Yet the modern internet is, in many ways, the direct descendant of Gutenberg’s workshop. The movable-type printing press proved that when information becomes affordable, accurate, and easy to share, society changes from the ground up. By taking knowledge out of locked libraries and placing it into the hands of ordinary people, the printing press sparked one of the greatest leaps forward in human history.
# """


# class Questions(BaseModel):
#     question: str = Field(description="Question of the quiz")
#     options: List[str] = Field(
#         description="Generate 4 options for the question, make sure the correct option is in the 4 options generated"
#     )
#     correct_option: str = Field(description="Correct answer for the question")


# class Quiz(BaseModel):
#     questions: List[Questions] = Field(description="list of questions")


# parser = StrOutputParser()
# quiz_parser = PydanticOutputParser(pydantic_object=Quiz)

# model_1 = init_chat_model(model="google_genai:gemini-3.5-flash-lite")

# model_2 = ChatGroq(model="openai/gpt-oss-120b")

# template_notes = PromptTemplate(
#     template="""
#     Generate important notes on the following topic,
#     {topic}
#     """,
#     input_variables=["topic"],
# )

# template_quiz = PromptTemplate(
#     template="""
#     Generate a Quiz on the following topic,
#     the number of questions you generate must be {num_questions}
#     {topic}, and follow the {format_instructions}
#     """,
#     input_variables=["topic"],
#     partial_variables={"format_instructions": quiz_parser.get_format_instructions()},
# )


# chain_notes = template_notes | model_1 | parser

# chain_quiz = template_quiz | model_2 | quiz_parser

# final_chain = RunnableParallel({"notes": chain_notes, "quiz": chain_quiz})

# response = final_chain.invoke({"topic": paragraph, "num_questions": 10})

# print(response)
# final_chain.get_graph().print_ascii()



## same code but using pydantic structured output instead of pydantic output parser

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from pydantic import BaseModel, Field
from typing import List
from langchain_groq import ChatGroq

load_dotenv()

paragraph = """
Few inventions in human history have reshaped society as deeply as the movable-type printing press. Before the middle of the fifteenth century, books were rare luxury items. Every single page had to be copied by hand, usually by monks working quietly in monasteries or by professional scribes employed by wealthy rulers. Making just one copy of a long book could take months or even years of painstaking labor. Because books were so expensive and scarce, most ordinary people never held one in their hands, and literacy remained limited to a tiny fraction of the population. When Johannes Gutenberg introduced his mechanical printing press in Mainz, Germany, around 1440, he did not just invent a faster way to make books—he triggered an information revolution that reshaped religion, science, politics, and everyday life across the globe.
Gutenberg’s genius lay in bringing together several existing ideas into one practical system. While woodblock printing had already been used in East Asia for centuries—including Bi Sheng’s movable ceramic type in eleventh-century China—European languages with smaller alphabets were uniquely suited to metal movable type. Gutenberg developed a durable metal alloy made of lead, tin, and antimony to cast individual letters that could be arranged into words, locked into a wooden frame, coated with thick oil-based ink, and pressed firmly onto paper using a modified screw press similar to those used for making wine or olive oil. Once a page was printed, the metal letters could be separated, cleaned, and reused to print a completely different page. What once took a scribe months to copy could now be produced in hundreds of identical copies within days.
The impact was immediate and explosive. Within a few decades of Gutenberg’s famous 42-line Bible, printing shops opened in major cities across Europe, from Venice and Paris to London and Krakow. By the year 1500, millions of books had rolled off European presses—more than scribes had produced in the previous thousand years combined. As the supply of books grew, their cost dropped dramatically. Suddenly, merchants, craftsmen, students, and curious townspeople could afford to buy books, pamphlets, and single-sheet broadsides. With reading material finally within reach, literacy rates began to climb steadily across social classes.
One of the earliest and most dramatic consequences of this print boom was the Protestant Reformation. In 1517, a German monk named Martin Luther wrote his Ninety-Five Theses, questioning certain practices of the Catholic Church. In an earlier era, his criticisms might have remained a local dispute among scholars. Instead, printers quickly translated Luther’s Latin text into German, printed thousands of copies, and distributed them across Europe within weeks. Ordinary people read his arguments directly in their own spoken language rather than relying solely on church officials to interpret Latin scripture for them. Print turned a theological debate into a mass movement that permanently divided Western Christianity and reshaped the political map of Europe.
Beyond religion, the printing press laid the foundation for the Scientific Revolution. Before print, scientific discoveries were fragile. A scholar might spend a lifetime studying astronomy, anatomy, or mathematics, only for their handwritten notes to be lost in a fire, damaged by dampness, or buried in a private library where few others ever saw them. Even when manuscripts were copied by hand, scribes frequently introduced spelling errors or misread complex diagrams. Printing solved both problems at once. Scientists could now publish exact, identical copies of their observations, star charts, and anatomical drawings for researchers across the continent to read, test, and build upon. Thinkers like Nicolaus Copernicus, Galileo Galilei, and Andreas Vesalius relied on printed books to share data, debate theories, and accelerate human knowledge at a pace never seen before.
The rise of printing also transformed languages and national identities. During the Middle Ages, Latin was the shared written language of educated Europeans, while everyday people spoke dozens of regional dialects that varied from village to village. To sell as many books as possible, printers began publishing in local vernacular languages such as English, French, German, and Italian. In doing so, they standardized spelling, grammar, and vocabulary. People living hundreds of miles apart began reading the same stories, laws, and news written in the same standardized language, helping to forge stronger shared cultural and national identities.
At the same time, rulers and authorities quickly realized that printed words could be dangerous to their power. Pamphlets criticizing unfair taxes, corrupt officials, or absolute monarchs could spread rapidly through cities and taverns, sparking public debate and political unrest. Governments responded with censorship laws, licensing rules, and lists of banned books, trying to control what printers could publish. Yet the technology proved nearly impossible to contain. When authorities shut down a press in one city, printers simply moved across a border, printed the banned material, and smuggled it back in. Over time, the spread of printed newspapers and political essays helped nurture modern ideas about free speech, public opinion, and democratic accountability.
Looking back from the digital age, it is easy to take instant access to information for granted. Today, anyone with a smartphone can read books, news, and scientific articles from around the world in seconds. Yet the modern internet is, in many ways, the direct descendant of Gutenberg’s workshop. The movable-type printing press proved that when information becomes affordable, accurate, and easy to share, society changes from the ground up. By taking knowledge out of locked libraries and placing it into the hands of ordinary people, the printing press sparked one of the greatest leaps forward in human history.
"""


class Questions(BaseModel):
    question: str = Field(description="Question of the quiz")
    options: List[str] = Field(
        description="Generate 4 options for the question, make sure the correct option is in the 4 options generated"
    )
    correct_option: str = Field(description="Correct answer for the question")


class Quiz(BaseModel):
    questions: List[Questions] = Field(description="list of questions")


parser = StrOutputParser()

model_1 = init_chat_model(model="google_genai:gemini-3.5-flash-lite")

# 1. Attach .with_structured_output(Quiz) directly to model_2
model_2 = ChatGroq(model="openai/gpt-oss-120b").with_structured_output(Quiz)

template_notes = PromptTemplate(
    template="""
    Generate important notes on the following topic,
    {topic}
    """,
    input_variables=["topic"],
)

# 2. Remove {format_instructions} and partial_variables
template_quiz = PromptTemplate(
    template="""
    Generate a Quiz on the following topic.
    The number of questions you generate must be {num_questions}.
    {topic}
    """,
    input_variables=["topic", "num_questions"],
)

chain_notes = template_notes | model_1 | parser

# 3. No quiz_parser needed at the end of chain_quiz
chain_quiz = template_quiz | model_2

final_chain = RunnableParallel({"notes": chain_notes, "quiz": chain_quiz})

response = final_chain.invoke({"topic": paragraph, "num_questions": 10})

print(response)
final_chain.get_graph().print_ascii()
