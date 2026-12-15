
from dataclasses import asdict, dataclass
import gettext
import json
import logging
import os


_ = gettext.gettext
log = logging.getLogger(__name__)


FNAME = "/tmp/gscreenshot-resume.json"


class CacheException(Exception):
    pass


@dataclass
class GscreenshotResume():
    """
    Tempfile for gscreenshot to pass args between sessions
    """

    delay: int = 0

    pointer: bool = False

    selection: bool = False

    def write(self) -> bool:
        """Writes the args to tmp"""
        try:
            with open(FNAME, "w", encoding="UTF-8") as resume_file:
                json.dump(asdict(self), resume_file, indent=2)
                log.debug("wrote resume file '%s'", FNAME)
                return True
        except FileNotFoundError:
            log.warning(_("unable to save resume file - file not found"))

        return False

    @staticmethod
    def load() -> "GscreenshotResume":
        """load the args file"""
        data = GscreenshotResume()

        if os.path.isfile(FNAME):
            with open(FNAME, "r", encoding="UTF-8") as resume_file:
                try:
                    data = GscreenshotResume(**json.load(resume_file))
                except (json.JSONDecodeError, TypeError) as exc:
                    log.warning(exc)

        try:
            os.remove(FNAME)
        except FileNotFoundError:
            pass

        return data
