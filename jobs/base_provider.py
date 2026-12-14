from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """Common interface for job discovery providers."""

    @abstractmethod
    def fetch_jobs(self):
        """Fetch jobs from the provider implementation."""
        raise NotImplementedError("Job providers must implement fetch_jobs")
