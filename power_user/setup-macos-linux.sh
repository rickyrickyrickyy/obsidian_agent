#!/usr/bin/env bash
set -euo pipefail

PACK_ROOT="${1:-$(pwd)}"

echo "PackRoot: ${PACK_ROOT}"

CURSOR_DIR="${PACK_ROOT}/.cursor"
WORKFLOW_DIR="${PACK_ROOT}/workflow"

mkdir -p "${CURSOR_DIR}"

if [[ ! -d "${WORKFLOW_DIR}" ]]; then
  echo "Missing workflow/ under pack root." >&2
  exit 1
fi

link_dir () {
  local link_path="$1"
  local target_path="$2"

  if [[ -e "${link_path}" ]]; then
    echo "Path already exists: ${link_path}" >&2
    echo "Remove it manually if you want to rewire." >&2
    exit 1
  fi

  ln -s "${target_path}" "${link_path}"
  echo "SYMLINK: ${link_path} -> ${target_path}"
}

link_dir "${CURSOR_DIR}/rules" "${WORKFLOW_DIR}/rules"
link_dir "${CURSOR_DIR}/skills" "${WORKFLOW_DIR}/skills"
link_dir "${CURSOR_DIR}/commands" "${WORKFLOW_DIR}/commands"

echo "Done. Restart Cursor for indexing."

