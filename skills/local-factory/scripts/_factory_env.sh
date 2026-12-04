# Shared by scripts/status and scripts/rollback. Resolves the factory checkout
# and the factory Python, then leaves R and PY set. Never uses the system
# python3 (3.9 on macOS) by default — that interpreter has no factory package.
#
# Resolution order for the checkout: FACTORY_ROOT, a walk up from this
# script looking for factory/learn/local_factory_skill.py, then
# $HOME/code/local-llm-software-factory if that tree exists.
# Resolution order for Python: FACTORY_PYTHON, then $HOME/.venvs/factory/bin/python.

_factory_here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

_factory_is_root() {
  [ -f "$1/factory/learn/local_factory_skill.py" ]
}

_factory_find_root() {
  if [ -n "${FACTORY_ROOT:-}" ]; then
    if _factory_is_root "${FACTORY_ROOT}"; then
      printf '%s\n' "${FACTORY_ROOT}"
      return 0
    fi
    echo "local-factory skill: FACTORY_ROOT is set but is not a factory checkout: ${FACTORY_ROOT}" >&2
    return 1
  fi
  local d="$_factory_here"
  local i
  for i in 1 2 3 4 5 6 7 8; do
    d="$(cd "$d/.." && pwd)" || return 1
    if _factory_is_root "$d"; then
      printf '%s\n' "$d"
      return 0
    fi
  done
  if _factory_is_root "${HOME}/code/local-llm-software-factory"; then
    printf '%s\n' "${HOME}/code/local-llm-software-factory"
    return 0
  fi
  return 1
}

_factory_find_py() {
  if [ -n "${FACTORY_PYTHON:-}" ]; then
    if [ -x "${FACTORY_PYTHON}" ]; then
      printf '%s\n' "${FACTORY_PYTHON}"
      return 0
    fi
    echo "local-factory skill: FACTORY_PYTHON is not executable: ${FACTORY_PYTHON}" >&2
    return 1
  fi
  if [ -x "${HOME}/.venvs/factory/bin/python" ]; then
    printf '%s\n' "${HOME}/.venvs/factory/bin/python"
    return 0
  fi
  echo "local-factory skill: factory python not found (set FACTORY_PYTHON, or install a factory virtualenv at $HOME/.venvs/factory)" >&2
  return 1
}

_factory_load() {
  R="$(_factory_find_root)" || {
    echo "local-factory skill: cannot find the factory checkout (set FACTORY_ROOT)" >&2
    return 1
  }
  PY="$(_factory_find_py)" || return 1
  export PYTHONPATH="$R${PYTHONPATH:+:$PYTHONPATH}"
}
