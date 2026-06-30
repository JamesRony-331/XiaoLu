package com.working.demo.mapper;

import com.working.demo.entity.po.BannerPO;
import com.working.demo.entity.po.NoticePO;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

@Mapper
public interface HomeMapper {

    List<BannerPO> selectBannerList();

    List<NoticePO> selectNoticeList(@Param("limit") Integer limit);

    NoticePO selectNoticeByNoticeId(@Param("noticeId") String noticeId);
}
