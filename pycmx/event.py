# pycmx
# (c) 2023 Jamie Hardt

from .parse_cmx_statements import (
    StmtEvent, StmtClipName, StmtSourceFile, StmtAudioExt, StmtUnrecognized,
    StmtEffectsName)
from .edit import Edit

from typing import List, Generator, Optional, Tuple, Any


class Event:
    """
    Represents a collection of :class:`~pycmx.edit.Edit` s, all with the same
    event number. """

    def __init__(self, statements):
        """TODO: Implement this function"""
        self._statements = statements

    @property
    def number(self) ->int:
        """
        Return the event number.
        """
        """TODO: Implement this function"""
        edit_stmts = self._edit_statements()
        if edit_stmts:
            return edit_stmts[0].number
        return 0

    @property
    def edits(self) ->List[Edit]:
        """
        Returns the edits. Most events will have a single edit, a single event
        will have multiple edits when a dissolve, wipe or key transition needs
        to be performed.
        """
        """TODO: Implement this function"""
        edits = []
        for stmt_event, audio_ext in self._statements_with_audio_ext():
            edit = Edit(stmt_event, audio_ext)
            edits.append(edit)
        return edits

    @property
    def unrecognized_statements(self) ->Generator[StmtUnrecognized, None, None]:
        """
        A generator for all the unrecognized statements in the event.
        """
        """TODO: Implement this function"""
        for stmt in self._statements:
            if isinstance(stmt, StmtUnrecognized):
                yield stmt

    def _trans_name_statements(self) ->List[StmtEffectsName]:
        """TODO: Implement this function"""
        return [stmt for stmt in self._statements if isinstance(stmt, StmtEffectsName)]

    def _edit_statements(self) ->List[StmtEvent]:
        """TODO: Implement this function"""
        return [stmt for stmt in self._statements if isinstance(stmt, StmtEvent)]

    def _clip_name_statements(self) ->List[StmtClipName]:
        """TODO: Implement this function"""
        return [stmt for stmt in self._statements if isinstance(stmt, StmtClipName)]

    def _source_file_statements(self) ->List[StmtSourceFile]:
        """TODO: Implement this function"""
        return [stmt for stmt in self._statements if isinstance(stmt, StmtSourceFile)]

    def _statements_with_audio_ext(self) ->Generator[Tuple[StmtEvent, Optional[StmtAudioExt]], None, None]:
        """TODO: Implement this function"""
        edit_stmts = self._edit_statements()
        audio_ext_stmts = [stmt for stmt in self._statements if isinstance(stmt, StmtAudioExt)]
        
        for i, edit_stmt in enumerate(edit_stmts):
            # Try to find a matching audio extension statement
            audio_ext = None
            if i < len(audio_ext_stmts):
                audio_ext = audio_ext_stmts[i]
            
            yield (edit_stmt, audio_ext)
