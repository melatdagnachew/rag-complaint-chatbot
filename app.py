import streamlit as st

# -----------------------------
# Mock RAG Pipeline
# Replace later with real pipeline
# -----------------------------
def rag_pipeline(question):

    question = question.lower()

    if "credit card" in question:
        answer = """
        Customers frequently report unauthorized charges,
        billing disputes, fraud concerns, and difficulty
        resolving issues with customer support.
        """

        sources = [
            "A card was opened under my name by a fraudster and I was unable to get assistance from the company.",
            "I disputed several charges but my claim was denied despite providing evidence.",
            "Unauthorized transactions appeared on my account and customer support was difficult to reach."
        ]

    elif "loan" in question:
        answer = """
        Loan customers commonly complain about payment
        processing issues, inaccurate account information,
        and communication problems with lenders.
        """

        sources = [
            "Payments were applied incorrectly causing account discrepancies.",
            "Customer service representatives provided conflicting information about my loan.",
            "My balance did not reflect payments I had already made."
        ]

    elif "money transfer" in question:
        answer = """
        Customers report delayed transfers, missing funds,
        and difficulties tracking transactions.
        """

        sources = [
            "Funds were sent but never arrived at the destination account.",
            "The transfer took significantly longer than promised.",
            "Customer support could not explain where the funds were."
        ]

    elif "savings" in question:
        answer = """
        Savings account complaints often involve account
        restrictions, access issues, and unexpected fees.
        """

        sources = [
            "I was unable to access my savings account online.",
            "Unexpected fees were charged without explanation.",
            "Account restrictions prevented me from withdrawing funds."
        ]

    else:
        answer = """
        Common complaints include fraud concerns,
        billing disputes, account access issues,
        transaction delays, and poor customer service.
        """

        sources = [
            "Customer service was unhelpful in resolving my issue.",
            "I experienced delays and unexpected charges.",
            "The company failed to provide a satisfactory resolution."
        ]

    return answer, sources


# -----------------------------
# Streamlit UI
# -----------------------------

st.set_page_config(
    page_title="CrediTrust Complaint Assistant",
    page_icon="💬",
    layout="wide"
)

st.title("💬 CrediTrust Complaint Analysis Assistant")

st.markdown("""
Ask questions about customer complaints across:

- Credit Cards
- Personal Loans
- Savings Accounts
- Money Transfers
""")

question = st.text_input(
    "Enter your question:"
)

col1, col2 = st.columns(2)

with col1:
    ask = st.button("Ask")

with col2:
    clear = st.button("Clear")

if clear:
    st.rerun()

if ask:

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:

        with st.spinner("Analyzing complaints..."):

            answer, sources = rag_pipeline(question)

        st.subheader("Answer")

        st.success(answer)

        st.subheader("Retrieved Sources")

        for i, source in enumerate(sources, start=1):

            with st.expander(f"Source {i}"):

                st.write(source)

st.markdown("---")
st.caption("CrediTrust Internal Complaint Analysis System")
