"""Read-only binding to the current production ledger backend for Issue #84.

This module identifies the exact legacy production-ledger owner that a future
``LedgerIntentWriter`` replacement must supersede.  The binding is evidence,
not a writer: it exposes no append method, resolves no credentials, registers
nothing with the runtime, and cannot commit ledger or StateStore data.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import inspect
import json
from pathlib import Path
import re
from types import MappingProxyType
from typing import Any, Mapping

import canonical_execution_ledger


VERSION = "stable-paper-core-v3-production-ledger-backend-binding-2026-12-18-v1"
BACKEND_OWNER = "canonical_execution_ledger.append_execution"
BACKEND_MODULE = "canonical_execution_ledger"
BACKEND_LEDGER_FILENAME = "canonical_execution_ledger.jsonl"
BACKEND_PATH_ENVIRONMENT_KEYS = (
    "STATE_DIR",
    "PERSISTENT_STATE_DIR",
    "RAILWAY_VOLUME_MOUNT_PATH",
)
_SHA256 = re.compile(r"[0-9a-f]{64}")


class ProductionLedgerBackendBindingError(ValueError):
    """Raised when the observed production ledger identity is incomplete."""


def _canonical_json(value: Mapping[str, Any]) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


@dataclass(frozen=True)
class ProductionLedgerBackendBinding:
    """Digest-bound, non-authoritative identity of the current ledger owner."""

    backend_owner: str
    backend_module: str
    backend_version: str
    ledger_filename: str
    owner_source_sha256: str
    path_environment_keys: tuple[str, ...]
    binding_sha256: str = ""
    runtime_registered: bool = False
    production_write_enabled: bool = False
    state_store_commit: bool = False
    places_orders: bool = False
    production_writer_connected: bool = False
    production_backend_bound: bool = True
    observational_only: bool = True
    version: str = VERSION

    def __post_init__(self) -> None:
        if (
            self.backend_owner != BACKEND_OWNER
            or self.backend_module != BACKEND_MODULE
            or self.ledger_filename != BACKEND_LEDGER_FILENAME
        ):
            raise ProductionLedgerBackendBindingError(
                "production ledger binding target identity mismatch"
            )
        source_digest = str(self.owner_source_sha256 or "").lower().strip()
        if not _SHA256.fullmatch(source_digest):
            raise ProductionLedgerBackendBindingError(
                "production ledger owner source requires an exact SHA-256 digest"
            )
        object.__setattr__(self, "owner_source_sha256", source_digest)
        environment_keys = tuple(str(value) for value in self.path_environment_keys)
        if environment_keys != BACKEND_PATH_ENVIRONMENT_KEYS:
            raise ProductionLedgerBackendBindingError(
                "production ledger path resolution contract mismatch"
            )
        object.__setattr__(self, "path_environment_keys", environment_keys)
        if (
            not self.backend_version
            or not self.production_backend_bound
            or not self.observational_only
            or any(
                (
                    self.runtime_registered,
                    self.production_write_enabled,
                    self.state_store_commit,
                    self.places_orders,
                    self.production_writer_connected,
                )
            )
        ):
            raise ProductionLedgerBackendBindingError(
                "production ledger binding cannot hold runtime or write authority"
            )
        expected = sha256(_canonical_json(self._digest_payload()).encode()).hexdigest()
        supplied = str(self.binding_sha256 or "").lower().strip()
        if supplied and supplied != expected:
            raise ProductionLedgerBackendBindingError(
                "production ledger backend binding digest mismatch"
            )
        object.__setattr__(self, "binding_sha256", expected)

    def _digest_payload(self) -> Mapping[str, Any]:
        return {
            "version": self.version,
            "backend_owner": self.backend_owner,
            "backend_module": self.backend_module,
            "backend_version": self.backend_version,
            "ledger_filename": self.ledger_filename,
            "owner_source_sha256": self.owner_source_sha256,
            "path_environment_keys": self.path_environment_keys,
            "runtime_registered": self.runtime_registered,
            "production_write_enabled": self.production_write_enabled,
            "state_store_commit": self.state_store_commit,
            "places_orders": self.places_orders,
            "production_writer_connected": self.production_writer_connected,
            "production_backend_bound": self.production_backend_bound,
            "observational_only": self.observational_only,
        }

    def descriptor(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {**self._digest_payload(), "binding_sha256": self.binding_sha256}
        )

    @classmethod
    def observe_current_owner(cls) -> "ProductionLedgerBackendBinding":
        """Bind exact code/path identity without reading or writing ledger rows."""
        owner = canonical_execution_ledger.append_execution
        if owner.__module__ != BACKEND_MODULE or owner.__name__ != "append_execution":
            raise ProductionLedgerBackendBindingError(
                "canonical production ledger owner callable mismatch"
            )
        ledger_filename = Path(canonical_execution_ledger.LEDGER_FILE).name
        if ledger_filename != BACKEND_LEDGER_FILENAME:
            raise ProductionLedgerBackendBindingError(
                "canonical production ledger filename mismatch"
            )
        owner_source = inspect.getsource(owner).encode("utf-8")
        return cls(
            backend_owner=BACKEND_OWNER,
            backend_module=BACKEND_MODULE,
            backend_version=str(canonical_execution_ledger.VERSION),
            ledger_filename=ledger_filename,
            owner_source_sha256=sha256(owner_source).hexdigest(),
            path_environment_keys=BACKEND_PATH_ENVIRONMENT_KEYS,
        )
