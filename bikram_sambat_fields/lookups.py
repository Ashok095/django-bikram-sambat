import datetime

import bikram_sambat
from django.db.models import Lookup


class BSYearLookup(Lookup):
    lookup_name = 'bs_year'

    def as_sql(self, compiler, connection):
        lhs, lhs_params = self.process_lhs(compiler, connection)
        rhs, rhs_params = self.process_rhs(compiler, connection)
        bs_year = int(rhs_params[0])

        # Start of the Bikram Sambat year
        start_bs_date = bikram_sambat.date(bs_year, 1, 1)
        start_ad_date = start_bs_date.togregorian()

        # End of the Bikram Sambat year
        end_bs_date = bikram_sambat.date(bs_year + 1, 1, 1)
        end_ad_date = end_bs_date.togregorian() - datetime.timedelta(days=1)

        params = [start_ad_date, end_ad_date]
        return '%s BETWEEN %%s AND %%s' % lhs, params

