from github import Github

class GitHubClient:

    def __init__(self, token: str):
        self.github = Github(token)

    def get_repositories(self):

        user = self.github.get_user()

        repos = []

        for repo in user.get_repos():

            repos.append({
                "name": repo.name,
                "description": repo.description,
                "stars": repo.stargazers_count,
                "forks": repo.forks_count,
                "language": repo.language,
                "url": repo.html_url
            })

        return repos