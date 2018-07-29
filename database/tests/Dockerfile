# CashPy
# Copyright 2018 Alexandre Martins (a.k.a Maral Afris). All rights reserved.
FROM registry.gitlab.com/maralafris/cashpy/database:latest

ENV TEST_PORT=5053

COPY requirements-dev.txt /

RUN pip install -r requirements-dev.txt

EXPOSE $TEST_PORT

CMD ["python", "-m", "pytest", \
     "--cov-report", "term", "--cov-report", "html:coverage", \
     "--cov=database", \
     "database/tests/" \
    ]
