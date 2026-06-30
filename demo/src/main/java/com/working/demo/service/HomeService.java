package com.working.demo.service;

import com.working.demo.entity.vo.home.BannerVO;
import com.working.demo.entity.vo.home.NoticeVO;

import java.util.List;

public interface HomeService {

    List<BannerVO> listBanners();

    List<NoticeVO> listNotices(Integer limit);

    NoticeVO noticeDetail(String noticeId);
}
