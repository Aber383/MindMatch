"""Study-style learning web application using Flask.

This module defines the Flask routes for landing page, individual
learning-style tools, a quiz interface, and a results handler that
computes the user's preferred learning style and renders advice.
"""

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    """Render the landing page with navigation options.

    The template includes links to the quiz and to each of the
    four learning-style tool pages.
    """
    return render_template('index.html')

@app.route('/visual')
def visual():
    """Display tools tailored for visual learners."""
    return render_template('visual.html')

@app.route('/auditory')
def auditory():
    """Display tools tailored for auditory learners."""
    return render_template('audio.html')

@app.route('/reading')
def reading():
    """Display tools tailored for reading/writing learners."""
    return render_template('reading.html')

@app.route('/kinesthetic')
def kinesthetic():
    """Display tools tailored for kinesthetic learners."""
    return render_template('kinesthetic.html')

@app.route('/quiz')
def quiz():
    """Serve the quiz interface to the user."""
    return render_template('quiz.html')

@app.route('/results', methods=['POST'])
def results():
    """Compute quiz results and render the recommendation page.

    The POSTed form contains one answer per question; the last
    answer acts as a tie-breaker. Counts are tallied for each learning
    style and the highest scoring category is selected. The resulting
    style and associated HTML fragment are passed to the template.
    """
    scores = {"visual": 0, "auditory": 0, "reading": 0, "kinesthetic": 0}

    answers_list = list(request.form.values())

    for answer in answers_list[:-1]:
        if answer in scores:
            scores[answer] += 1

    max_score = max(scores.values())
    tied_styles = [s for s, v in scores.items() if v == max_score]

    if len(tied_styles) > 1 and answers_list:
        tie_breaker = answers_list[-1]
        if tie_breaker in tied_styles:
            best_style = tie_breaker
        else:
            best_style = tied_styles[0]
    else:
        best_style = max(scores, key=scores.get)

    recommendations = {
        "visual": """
        <p><strong>You learn best by seeing information.</strong></p>
        <p>Your brain likes patterns, images, colors, and spatial organization.</p>
        <h3>Best Study Techniques</h3>
        <ul>
            <li>Use diagrams, charts, flowcharts, and mind maps</li>
            <li>Color-code your notes (definitions, examples, formulas)</li>
            <li>Turn notes into visual summaries (tables, timelines)</li>
            <li>Watch educational videos instead of only reading</li>
        </ul>
        <h3>How to Study Smarter</h3>
        <ul>
            <li>Replace paragraphs with visual breakdowns</li>
            <li>Draw out processes instead of memorizing them</li>
            <li>Use flashcards with pictures + keywords</li>
            <li>Sit where you can clearly see the board or screen</li>
        </ul>
        <h3>Tools You Should Use</h3>
        <ul>
            <li>Canva / Notion / OneNote</li>
            <li>YouTube (animations & explainers)</li>
            <li>Whiteboards</li>
            <li>Sticky Notes</li>
        </ul>
        """,
        "auditory": """
        <p><strong>You learn best by hearing information.</strong></p>
        <p>Your brain processes ideas most effectively through sound, discussion, and verbal explanation.</p>
        <h3>Best Study Techniques</h3>
        <ul>
            <li>Listen to lectures, podcasts, and audiobooks</li>
            <li>Study by explaining concepts out loud</li>
            <li>Participate in group discussions or study groups</li>
            <li>Record yourself summarizing topics and replay them</li>
        </ul>
        <h3>How to Study Smarter</h3>
        <ul>
            <li>Read notes out loud instead of silently</li>
            <li>Teach the material to someone else</li>
            <li>Use mnemonic devices and rhymes</li>
        </ul>
        <h3>Tools You Should Use</h3>
        <ul>
            <li>Podcasts / Audiobooks</li>
            <li>Voice memos</li>
            <li>Study groups</li>
            <li>YouTube lectures</li>
        </ul>
        """,
        "reading": """
        <p><strong>You learn best by reading and writing.</strong></p>
        <p>Your brain understands information through words, text, and written explanations.</p>
        <h3>Best Study Techniques</h3>
        <ul>
            <li>Read textbooks, articles, and notes carefully</li>
            <li>Rewrite notes in your own words</li>
            <li>Create summaries and outlines</li>
            <li>Make detailed flashcards</li>
        </ul>
        <h3>How to Study Smarter</h3>
        <ul>
            <li>Turn diagrams into written explanations</li>
            <li>Write practice questions and answer them</li>
            <li>Keep a study journal or notebook</li>
            <li>Use lists, definitions, and structured notes</li>
        </ul>
        <h3>Tools You Should Use</h3>
        <ul>
            <li>Notion / Google Docs</li>
            <li>Flashcards</li>
            <li>Textbooks & articles</li>
            <li>Study guides</li>
        </ul>
        """,
        "kinesthetic": """
        <p><strong>You learn best by doing.</strong></p>
        <p>Your brain understands concepts through movement, hands-on activities, and real-world practice.</p>
        <h3>Best Study Techniques</h3>
        <ul>
            <li>Learn through experiments and practice problems</li>
            <li>Use physical objects or models when studying</li>
            <li>Act out processes or scenarios</li>
            <li>Take frequent breaks and move while studying</li>
        </ul>
        <h3>How to Study Smarter</h3>
        <ul>
            <li>Apply concepts to real-life examples</li>
            <li>Study in short, active sessions</li>
            <li>Teach concepts while writing or drawing</li>
            <li>Use gestures and movement to reinforce memory</li>
        </ul>
        <h3>Tools You Should Use</h3>
        <ul>
            <li>Labs and hands-on activities</li>
            <li>Flashcards you can physically sort</li>
            <li>Whiteboards</li>
            <li>Practice-based apps</li>
        </ul>
        """
    }

    return render_template("results.html", style=best_style, recommendation=recommendations[best_style])

if __name__ == '__main__':
    app.run(debug=True)
