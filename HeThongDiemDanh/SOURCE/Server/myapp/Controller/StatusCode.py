

class Response(object):
    SUCCESS = {'code': 200, 'message': 'Success.'}
    CREATED = {'code': 201, 'message': 'Created'}
    ERROR = {'code': 500, 'message': 'Fail.'}
    UNAUTHORIZED = {'code': 401, 'message': 'Could not verify'}
    FORBIDDEN = {'code': 403, 'message': 'Could not verify'}
    NOT_FOUND = {'code': 404, 'message': 'Not found.'}
    NOT_AUTHENTICATION = {'code': 601, 'message': 'Not found.'}

    def __init__(self):
        self.code = 0
        self.message = ''
        self.data = {}
        self.status = 10

    def create(self, params, data = {}):
        self.code = params['code']
        self.message = params['message']
        self.data = data