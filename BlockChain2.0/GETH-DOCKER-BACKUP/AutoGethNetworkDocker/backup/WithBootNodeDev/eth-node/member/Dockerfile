FROM ethereum/client-go:alltools-latest

RUN apk update && apk add bash

ADD start.sh /root/start.sh
RUN chmod +x /root/start.sh

ENTRYPOINT /root/start.sh