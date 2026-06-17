from app.services.client import GitHubClient
from app.generators.readme_generator import ReadmeGenerator
from app.models.request_models import PreviewRequest
from fastapi import FastAPI

app = FastAPI()

@app.post("/preview")
def preview(request: PreviewRequest):

    github = GitHubClient(request.token)

    repos = github.get_repositories()

    markdown = ReadmeGenerator.generate(repos)

    return {
        "repositories": repos,
        "markdown": markdown
    }