#!/usr/bin/env bash

cd "$(dirname "$0")" || exit 1

HOST="127.0.0.1"
PORTA=8000

# ==================== OTIMIZACAO ====================

export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1

# ==================== SERVIDOR ====================

 .venv/bin/python -m uvicorn robo.web.servidor:app \
    --host "$HOST" \
    --port "$PORTA" \
    --workers 1 \
    --no-access-log \
    --log-level warning &

PID_SERVIDOR=$!

sleep 3

# ==================== CLOUDFLARE ====================

cloudflared tunnel \
    --url "http://$HOST:$PORTA" \
    --no-autoupdate \
    > cloudflare.log 2>&1 &

PID_TUNEL=$!

trap 'kill "$PID_SERVIDOR" "$PID_TUNEL" 2>/dev/null' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

# ==================== LINKS ====================

while kill -0 "$PID_TUNEL" 2>/dev/null &&
      kill -0 "$PID_SERVIDOR" 2>/dev/null; do

    URL=$(grep -oE \
        'https://[a-zA-Z0-9-]+\.trycloudflare\.com' \
        cloudflare.log | head -n 1)

    if [[ -n "$URL" ]]; then

        echo
        echo "Aluno:     $URL/aluno/"
        echo "Professor: $URL/professor/"
        echo

        break
    fi

    sleep 1
done

wait -n "$PID_SERVIDOR" "$PID_TUNEL"