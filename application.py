from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return """
    <h1>Welcome to My PaaS Experiment</h1>
    <p>Application deployed successfully using Render!</p>
    """

if __name__ == "__main__":
    application.run()