import git

class RepositoryReader:
    def __init__(self):
        pass

    def clone_repo(self, repo_url):
        repo_path = "repo"
        try:
            git.Repo.clone_from(repo_url, repo_path)
        except:
            pass
        return repo_path