"""仅验证共享数据库与 Redis 的连接配置，不启动服务。"""
import unittest
from urllib.parse import parse_qs, unquote, urlsplit

from common.core.config import BaseConfig


class SharedConfigTests(unittest.TestCase):
    def test_redis_acl_credentials_are_encoded(self):
        config = BaseConfig(_env_file=None, redis_username='xianyu', redis_password='a@b:/', redis_db=15)
        url = urlsplit(config.redis_url)
        self.assertEqual(unquote(url.username), 'xianyu')
        self.assertEqual(unquote(url.password), 'a@b:/')
        self.assertEqual(url.path, '/15')

    def test_mysql_ca_remains_required_without_hostname_check(self):
        config = BaseConfig(_env_file=None, MYSQL_SSL_CA='/run/shared/ca.pem', MYSQL_SSL_CHECK_HOSTNAME=False)
        for url in (config.database_url, config.async_database_url):
            self.assertEqual(parse_qs(urlsplit(url).query), {
                'ssl_ca': ['/run/shared/ca.pem'], 'ssl_check_hostname': ['false'],
            })

    def test_mysql_hostname_check_is_default(self):
        config = BaseConfig(_env_file=None, MYSQL_SSL_CA='/run/ca.pem')
        self.assertEqual(parse_qs(urlsplit(config.database_url).query)['ssl_check_hostname'], ['true'])


if __name__ == '__main__':
    unittest.main()
