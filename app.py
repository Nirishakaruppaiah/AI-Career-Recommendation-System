
import streamlit as st
import pandas as pd

from recommender import recommend_career, generate_roadmap
from database import (
    initialize_database,
    save_recommendations,
    get_saved_history
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Career Recommendation System",
    page_icon="🎯",
    layout="wide"
)

initialize_database()


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: bold;
    text-align: center;
    color: #2563EB;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 17px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🎯 AI Career Recommendation System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Discover your career path and build the skills you need.</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 4. USER INPUT
# ==========================================

st.header("👤 Enter Your Details")

with st.form("career_form"):

    name = st.text_input(
        "Your Name",
        placeholder="Enter your name"
    )

    skills = st.text_area(
        "Your Technical Skills",
        placeholder="Example: Python, Java, SQL, React, Machine Learning"
    )

    interest = st.selectbox(
        "Select Your Career Interest",
        [
            "Software Development",
            "Artificial Intelligence",
            "Data Science",
            "Web Development",
            "Cloud Computing",
            "Cybersecurity",
            "Data Analysis"
        ]
    )

    submitted = st.form_submit_button(
        "🎯 Recommend Careers",
        use_container_width=True
    )


# ==========================================
# 5. GENERATE RECOMMENDATIONS
# ==========================================

if submitted:

    if not name.strip() or not skills.strip():

        st.warning(
            "Please enter your name and technical skills."
        )

    else:

        recommendations = recommend_career(
            skills,
            interest
        )

        profile_id = save_recommendations(
            name,
            skills,
            interest,
            recommendations
        )

        st.success(
            f"Hello {name}! Your career recommendations are ready."
        )

        st.info(
            f"Your profile has been saved successfully. Profile ID: {profile_id}"
        )


        # ==================================
        # 6. USER PROFILE
        # ==================================

        st.header("📋 Your Profile")

        col1, col2 = st.columns(2)

        with col1:

            st.write(f"**Name:** {name}")
            st.write(f"**Career Interest:** {interest}")

        with col2:

            st.write(f"**Technical Skills:** {skills}")

        st.divider()


        # ==================================
        # 7. CAREER RECOMMENDATIONS
        # ==================================

        st.header("🏆 Top 3 Career Recommendations")

        for rank, (_, career) in enumerate(
            recommendations.iterrows(),
            start=1
        ):

            with st.container(border=True):

                st.subheader(
                    f"#{rank} {career['Career']}"
                )

                st.write(career["Description"])

                st.write(
                    f"**Skill Similarity:** "
                    f"{career['Skill Similarity']:.2f}"
                )

                st.write(
                    f"**Overall Match Score:** "
                    f"{career['Match Score']:.2f}"
                )

                st.progress(
                    min(
                        max(float(career["Match Score"]), 0.0),
                        1.0
                    )
                )

                # ==================================
                # CAREER READINESS SCORE
                # ==================================

                st.markdown("#### 🎯 Career Readiness Score")

                readiness = float(career["Readiness Score"])

                st.metric(
                    "Your Career Readiness",
                    f"{readiness:.1f}%"
                )

                st.progress(
                    min(max(readiness / 100, 0.0), 1.0)
                )

                if readiness >= 75:

                    st.success("You are well prepared for this career!")

                elif readiness >= 40:

                    st.info("You have a good foundation. Keep learning!")

                else:

                    st.warning("Focus on learning the missing skills.")

                st.divider()


                # ==================================
                # 8. SKILL GAP ANALYSIS
                # ==================================

                st.markdown("#### 🔍 Skill Gap Analysis")

                existing = career["Existing Skills"]
                missing = career["Missing Skills"]

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown("**✅ Skills You Already Have**")

                    if existing:

                        for skill in existing:
                            st.write(f"• {skill.title()}")

                    else:

                        st.write("No matching skills found.")

                with col2:

                    st.markdown("**📚 Skills You Need to Learn**")

                    if missing:

                        for skill in missing:
                            st.write(f"• {skill.title()}")

                    else:

                        st.success(
                            "You have all the listed career skills!"
                        )


                # ==================================
                # 9. LEARNING ROADMAP
                # ==================================

                st.markdown("#### 🗺️ Your Learning Roadmap")

                if missing:

                    roadmap = generate_roadmap(missing)

                    for skill, topics in roadmap.items():

                        with st.expander(
                            f"Learn {skill.title()}"
                        ):

                            for step, topic in enumerate(
                                topics,
                                start=1
                            ):

                                st.write(
                                    f"{step}. {topic}"
                                )

                else:

                    st.success(
                        "No skill gaps identified for this career profile."
                    )


        # ==================================
        # 10. CAREER COMPARISON CHART
        # ==================================

        st.divider()

        st.header("📊 Career Match Comparison")

        chart_data = recommendations.set_index("Career")[
            "Match Score"
        ]

        st.bar_chart(chart_data)


        # ==================================
        # 11. READINESS COMPARISON
        # ==================================

        st.header("📈 Career Readiness Comparison")

        readiness_chart = recommendations.set_index("Career")[
            "Readiness Score"
        ]

        st.bar_chart(readiness_chart)


        # ==================================
        # 12. DOWNLOAD REPORT
        # ==================================

        st.divider()

        st.header("📥 Download Career Report")

        report = recommendations.copy()

        report.insert(
            0,
            "Rank",
            range(1, len(report) + 1)
        )

        report.insert(1, "Student Name", name)
        report.insert(2, "Career Interest", interest)

        report["Existing Skills"] = report[
            "Existing Skills"
        ].apply(lambda x: ", ".join(x))

        report["Missing Skills"] = report[
            "Missing Skills"
        ].apply(lambda x: ", ".join(x))

        csv_data = report.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download Career Report",
            data=csv_data,
            file_name="career_recommendation_report.csv",
            mime="text/csv",
            use_container_width=True
        )


# ==========================================
# 13. DATABASE HISTORY
# ==========================================

st.divider()

st.header("🗄️ Saved Recommendation History")

with st.expander("View saved profiles and recommendations"):

    history = get_saved_history()

    if not history.empty:

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

        history_csv = history.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Database History",
            data=history_csv,
            file_name="career_database_history.csv",
            mime="text/csv"
        )

    else:

        st.info("No saved recommendations available yet.")


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Career Recommendation System  "
    
)
